// X web timelines. Keep unknown layouts and never log response data.
(function () {
  "use strict";
  const route = /^https:\/\/(?:x|twitter)\.com\/i\/api\/graphql\/[A-Za-z0-9_-]+\/(?:HomeTimeline|HomeLatestTimeline|TweetDetail|ConversationTimeline|SearchTimeline|UserTweets|UserTweetsAndReplies|ListLatestTweetsTimeline|CommunityTweetsTimeline|ExplorePage)(?:[?#]|$)/;
  function paid(entry) {
    if (!entry || typeof entry !== "object") return false;
    const id = entry.entryId || "";
    const content = entry.content || entry.item || entry;
    const item = content.itemContent || {};
    const result = item.tweet_results && item.tweet_results.result;
    const event = content.clientEventInfo || entry.clientEventInfo;
    const timeline = event && event.details && event.details.timelinesDetails;
    return /(?:^|-)(?:promoted-tweet|promotedTweet)-/i.test(id) ||
      !!(content.promotedMetadata || item.promotedMetadata ||
        (result && result.promotedMetadata) ||
        (timeline && timeline.injectionType === "ForYouPromoted"));
  }

  function clean(body) {
    if (typeof body !== "string" || !body || body.length > 4194304 ||
        !/promoted/i.test(body)) return {};
    const data = JSON.parse(body);
    let changed = false;
    function filter(list) {
      return list.filter(entry => {
        if (paid(entry)) {
          changed = true;
          return false;
        }
        const content = entry && entry.content;
        if (content && Array.isArray(content.items) && content.items.length) {
          content.items = filter(content.items);
          return content.items.length > 0;
        }
        return true;
      });
    }
    function visit(node) {
      if (!node || typeof node !== "object") return;
      if (Array.isArray(node.instructions)) {
        for (const step of node.instructions) {
          if (!step) continue;
          for (const key of ["entries", "moduleItems"]) {
            if (Array.isArray(step[key])) step[key] = filter(step[key]);
          }
        }
      }
      for (const key of Object.keys(node)) {
        if (key !== "instructions") visit(node[key]);
      }
    }
    visit(data && data.data);
    if (!changed) return {};
    // Avoid rewriting unquoted 64-bit IDs that JSON.parse would round.
    const tokens = body.replace(/"(?:[^"\\]|\\.)*"/g, '""');
    if (/\d{16,}/.test(tokens)) return {};
    return {body: JSON.stringify(data)};
  }

  let output = {};
  try {
    if (route.test($request.url)) output = clean($response.body);
  } catch (_) { /* Pass through unrecognized responses. */ }
  $done(output);
})();
