// X timelines: only examine structural markers, never the text of a post.
// Keep the route in sync with Module.sgmodule. Do not log request or user data.
(function () {
  "use strict";
  const route = /^https?:\/\/(?:(?:api\.)?(?:x|twitter)\.com|albtls\.t\.co)\/(?:(?:i\/)?(?:api\/)?graphql\/[^/?#]+\/(?:[A-Za-z0-9_]*[Tt]imeline[A-Za-z0-9_]*|TweetDetail(?:V[0-9]+)?|UserTweets|UserTweetsAndReplies|UserMedia|Bookmarks|ExplorePage|TweetResultByRestId|TweetReplies(?:V[0-9]+)?|ConversationDetail(?:V[0-9]+)?)|(?:i\/api\/)?(?:[0-9.]+\/)?timeline\/[A-Za-z0-9_./-]+)(?:[?#]|$)/;
  const adId = /(?:^|[-_])(?:promoted[A-Za-z]*|advertisement|ad)(?:[-_]|$)/i;
  const label = /^(?:ad|promoted|sponsored|advertisement|广告|廣告|推广|推廣)$/i;
  const signal = /promoted|advertisement|sponsored|(?:^|[-_])ad(?:[-_]|$)/i;
  function marked(v) {
    if (!v || typeof v !== "object") return false;
    const event = v.clientEventInfo || v.client_event_info || {};
    const details = event.details || {};
    const timeline = details.timelinesDetails || details.timelines_details || {};
    const advertiser = v.advertiser_results || v.advertiserResults;
    const media = (v.extended_entities || v.entities || {}).media;
    const context = v.socialContext || v.social_context || {};
    return !!(v.promotedMetadata || v.promoted_metadata || v.promotedContent ||
      v.promoted_content || v.adMetadata || v.ad_metadata || v.adImpressionId ||
      v.ad_impression_id || v.ext_has_promoted_metadata === true ||
      v.ext_has_promoted === true || (advertiser && advertiser.result) ||
      (Array.isArray(media) && media.some(m => {
        const info = m && m.additional_media_info;
        return info && (info.advertiser || info.monetizable === true);
      })) ||
      v.isPromoted === true || v.is_promoted === true ||
      label.test(v.disclosureType || v.disclosure_type || v.scribe_key) ||
      label.test(context.text) || signal.test(context.contextType) ||
      signal.test(v.injectionType || v.injection_type) ||
      signal.test(timeline.injectionType || timeline.injection_type) ||
      signal.test(event.action) || (typeof details === "string" && signal.test(details)) ||
      signal.test(details.injectionType || details.injection_type) ||
      signal.test(event.component) || signal.test(event.element) ||
      /Promoted|Advertisement|^Ad(?:$|[A-Z])/.test(v.__typename || v.entryType || v.itemType || v.item_type) ||
      /ads-api\.twitter\.com|Twitter for Advertisers/i.test(v.source) ||
      ((v.placementTracking || v.placement_tracking) && (v.impressionId || v.impression_id)));
  }

  let state = "empty-or-large", removed = 0, groups = 0;
  function clean(body) {
    if (typeof body !== "string" || !body || body.length > 16777216) return {};
    // Preserve long integer literals in legacy payloads without changing their type.
    state = "guard";
    const marker = "__srXInt_";
    if (body.includes(marker) || /\\u005[fF]/.test(body)) return {};
    const exact = body.replace(/"(?:[^"\\]|\\.)*"|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?/g,
      token => /^-?\d{16,}$/.test(token) ? '"' + marker + token + '"' : token);
    state = "not-json";
    let root = JSON.parse(exact);
    if (!root || typeof root !== "object") return {};
    state = "json";
    const tweets = (root.globalObjects || {}).tweets || {};
    let changed = false;
    function keep(e) {
      if (!e || typeof e !== "object") return true;
      const id = e.entryId || e.entry_id || "";
      const c = e.content || e.item || e;
      if (/^cursor[-_]/i.test(id) || c.entryType === "TimelineTimelineCursor") return true;
      const item = c.itemContent || c.item_content || c.item || c;
      const res = (item.tweet_results || item.tweetResults || {}).result || {};
      const tweet = res.tweet || res;
      const legacy = item.tweet || {};
      if (adId.test(id) || [e,c,item,res,tweet,tweet.legacy,tweet.card,legacy,legacy.legacy,item.card,
          tweets[legacy.id || item.tweetId]].some(marked)) {
        removed++;
        changed = true;
        return false;
      }
      const group = c.timelineModule || c.timeline_module || c;
      if (Array.isArray(group.items) && group.items.length) {
        group.items = group.items.filter(keep);
        if (!group.items.length) return false;
      }
      return true;
    }
    function instruction(step) {
      if (!step || typeof step !== "object") return true;
      for (const part of [step,step.addEntries,step.addToModule,step.replaceEntry,
          step.add_entries,step.add_to_module,step.replace_entry]) {
        if (!part) continue;
        for (const key of ["entries","moduleItems","module_items"]) {
          if (Array.isArray(part[key])) part[key] = part[key].filter(keep);
        }
        if (part.entry && !keep(part.entry)) return false;
      }
      return true;
    }
    // Walk every response array, including batches and unlabelled reply modules.
    // Leave cursors and text untouched. Drop only the containing list item.
    function visit(node) {
      if (!node || typeof node !== "object") return;
      for (const key of Object.keys(node)) {
        const value = node[key];
        if (Array.isArray(value)) {
          if (/^(?:entries|moduleItems|module_items|instructions|items)$/.test(key)) groups++;
          const accept = key === "instructions" ? instruction : keep;
          node[key] = value.filter(accept);
          for (const child of node[key]) visit(child);
        } else if (value && typeof value === "object") visit(value);
      }
    }
    if (Array.isArray(root)) { root = root.filter(keep); for (const child of root) visit(child); }
    else visit(root);
    if (!changed) return {};
    return {body: JSON.stringify(root).replace(/"__srXInt_(-?\d{16,})"/g, "$1")};
  }
  // Only report fixed endpoint labels and counters to the local log.
  function report(url, output) {
    const host = /^https?:\/\/([^/]+)\//.exec(url)[1];
    const path = url.split(/[?#]/)[0];
    const op = path.match(/\/(TweetDetail|TweetReplies|ConversationDetail|ConversationTimeline|HomeTimeline|HomeLatestTimeline|SearchTimeline|TweetResultByRestId)(?:V[0-9]+)?$/);
    const kind = op ? op[1] : /\/timeline\/conversation\//.test(path) ? "legacy-replies" : "other-list";
    console.log("[XFilter4] " + host + " " + kind + " " + state +
      " lists=" + groups + " removed=" + (output.body ? removed : 0));
  }
  let output = {};
  try {
    if (route.test($request.url)) {
      try { output = clean($response.body); }
      catch (_) { if (state !== "not-json") state = "error"; }
      try { report($request.url, output); } catch (_) { /* Logging is optional. */ }
    }
  } catch (_) { /* Preserve the response if metadata is unavailable. */ }
  $done(output);
})();
