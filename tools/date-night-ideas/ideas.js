// Date night idea generator: plain JS, no storage, no network, no cookies.
// Each idea: id (stable, used in #links, so only ever append), title, how, where ("home" | "out"), cost (0 free, 1 cheap, 2 treat).
(function () {
  var IDEAS = [
    { id: 1, t: "Blind taste test", h: "Buy five kinds of one thing (chocolate, chips, sparkling water) and rank them with your eyes closed.", w: "home", c: 1 },
    { id: 2, t: "Cook a dish from a country neither of you has visited", h: "Pick the country with a spin of a globe or a random map, then find one recipe and cook it together.", w: "home", c: 1 },
    { id: 3, t: "Living room picnic", h: "Blanket on the floor, finger food, candles, no table allowed.", w: "home", c: 1 },
    { id: 4, t: "Two-person book club", h: "Each pick a short story or a long article, read both, then talk it over with dessert.", w: "home", c: 0 },
    { id: 5, t: "Recreate your first date", h: "Same food, same music, same outfit if you still have it. Compare memories of what happened.", w: "home", c: 1 },
    { id: 6, t: "Build a blanket fort and watch a movie in it", h: "Chairs, sheets, fairy lights. The fort is the date; the movie is a bonus.", w: "home", c: 0 },
    { id: 7, t: "Question night", h: "Take turns asking questions you have never asked each other. No phones until you have each answered ten.", w: "home", c: 0 },
    { id: 8, t: "At-home spa evening", h: "Face masks, foot soak, a playlist and ten-minute shoulder rubs in turn.", w: "home", c: 1 },
    { id: 9, t: "Make your own pizzas", h: "One base each, every topping you can find, and a vote for the best one.", w: "home", c: 1 },
    { id: 10, t: "Old photos night", h: "Go through photos from before you met and tell the story behind each one.", w: "home", c: 0 },
    { id: 11, t: "Paint each other's portrait", h: "Ten minutes each, no peeking. Hang the results on the fridge.", w: "home", c: 1 },
    { id: 12, t: "Board game tournament", h: "Best of three across three different games. Loser makes breakfast.", w: "home", c: 0 },
    { id: 13, t: "Write letters to open in a year", h: "Write to each other about this year, seal them and put a date on the envelope.", w: "home", c: 0 },
    { id: 14, t: "Learn a dance from a video", h: "Pick a short routine online and practise until you can do it once without laughing.", w: "home", c: 0 },
    { id: 15, t: "Breakfast for dinner", h: "Pancakes, eggs, coffee or cocoa, at 8 p.m. in pyjamas.", w: "home", c: 1 },
    { id: 16, t: "Plan a dream trip", h: "Budget and dates don't matter. Pick the place, the hotel and what you'd do each day.", w: "home", c: 0 },
    { id: 17, t: "Make a playlist of your relationship", h: "Each add songs that remind you of a moment together and explain why.", w: "home", c: 0 },
    { id: 18, t: "Puzzle and wine (or tea)", h: "A 500-piece puzzle, something to sip and a rule that you finish the edges first.", w: "home", c: 1 },
    { id: 19, t: "Bake something you've never baked", h: "Croissants, macarons, bread. It's fine if it fails.", w: "home", c: 1 },
    { id: 20, t: "Stargazing from the back yard or a balcony", h: "Lights off, a star map app, blankets and a hot drink.", w: "home", c: 0 },
    { id: 21, t: "Karaoke in the kitchen", h: "Lyrics videos on the TV, a wooden spoon each for a microphone.", w: "home", c: 0 },
    { id: 22, t: "Swap-and-cook challenge", h: "Each buy three surprise ingredients; the other has to cook with them.", w: "home", c: 1 },
    { id: 23, t: "Make a time capsule", h: "Fill a box with tickets, notes and photos from this year and pick a date to open it.", w: "home", c: 0 },
    { id: 24, t: "Movie marathon by theme", h: "Pick a theme (heists, the '90s, one director) and watch three back to back.", w: "home", c: 0 },
    { id: 25, t: "Write a bucket list together", h: "Twenty things to do as a couple, from tiny to huge. Circle one to do this month.", w: "home", c: 0 },
    { id: 26, t: "Sunrise walk with coffee", h: "Set the alarm, take a flask and watch the sun come up somewhere with a view.", w: "out", c: 0 },
    { id: 27, t: "Explore a neighbourhood you never go to", h: "Take a bus or train to a part of town you don't know and walk it with no plan.", w: "out", c: 0 },
    { id: 28, t: "Thrift store outfit challenge", h: "Ten dollars each to buy the other a full outfit. Wear them to dinner.", w: "out", c: 1 },
    { id: 29, t: "Farmers market and cook what you find", h: "Buy what looks best, with no list, then make lunch from it.", w: "out", c: 1 },
    { id: 30, t: "Picnic in the park", h: "Sandwiches, fruit, a blanket and a card game.", w: "out", c: 1 },
    { id: 31, t: "Go to a free museum night", h: "Many museums have a free evening each month. Each pick one piece to show the other.", w: "out", c: 0 },
    { id: 32, t: "Mini golf rematch", h: "Keep score honestly. Loser buys ice cream.", w: "out", c: 1 },
    { id: 33, t: "Dessert crawl", h: "Three places, one dessert at each, split everything.", w: "out", c: 1 },
    { id: 34, t: "Take a class together", h: "Pottery, salsa, cooking, climbing. Anything neither of you has done.", w: "out", c: 2 },
    { id: 35, t: "Day hike with a packed lunch", h: "Pick a trail you haven't done and eat at the best view.", w: "out", c: 0 },
    { id: 36, t: "Watch the sunset somewhere high", h: "A hill, a rooftop, a parking garage. Bring a snack and stay until the lights come on.", w: "out", c: 0 },
    { id: 37, t: "Bookstore date", h: "Twenty minutes to find a book for each other, under a set price. Swap over coffee.", w: "out", c: 1 },
    { id: 38, t: "Open mic or comedy night", h: "Small venue, cheap drinks. Bonus points if one of you signs up.", w: "out", c: 1 },
    { id: 39, t: "Arcade or bowling night", h: "Pick the game, set a stake, play best of three.", w: "out", c: 1 },
    { id: 40, t: "Be tourists in your own city", h: "Do the thing visitors do that you've always skipped, and take the cheesy photo.", w: "out", c: 1 },
    { id: 41, t: "Bike ride to somewhere for lunch", h: "Rent bikes if you need to and ride to a café you've never tried.", w: "out", c: 1 },
    { id: 42, t: "Go to a local game", h: "Minor-league, college or a local club. Cheap seats, hot dogs, pick a side.", w: "out", c: 1 },
    { id: 43, t: "Fancy dinner at the bar", h: "Same restaurant you'd save for a big night, but sit at the bar and share small plates.", w: "out", c: 2 },
    { id: 44, t: "Food truck tour", h: "Find a spot with several trucks and share one thing from each.", w: "out", c: 1 },
    { id: 45, t: "Rent a boat or kayak", h: "An hour on the water, paddling badly together.", w: "out", c: 2 },
    { id: 46, t: "Botanical garden stroll", h: "Find the strangest plant there and give it a name.", w: "out", c: 1 },
    { id: 47, t: "Live music somewhere small", h: "A jazz bar, a band at a pub, a busker in the park. Stay for the whole set.", w: "out", c: 1 },
    { id: 48, t: "Weekend away by train", h: "Pick the furthest place you can reach in two hours and stay one night.", w: "out", c: 2 },
    { id: 49, t: "Ice skating or roller skating", h: "Hold hands, mostly so neither of you falls.", w: "out", c: 1 },
    { id: 50, t: "Photo walk", h: "Each take ten photos on a theme (red things, doors, shadows) and pick each other's best.", w: "out", c: 0 },
    { id: 51, t: "Volunteer together for a morning", h: "An animal shelter, a park clean-up or a food bank. Lunch after.", w: "out", c: 0 },
    { id: 52, t: "Try a cuisine you've never eaten", h: "Find a restaurant from a country neither of you knows and let the waiter choose.", w: "out", c: 2 },
    { id: 53, t: "Escape room", h: "Find out how well you work together under a 60-minute clock.", w: "out", c: 2 },
    { id: 54, t: "Drive-in or outdoor cinema", h: "Bring pillows, popcorn and a blanket.", w: "out", c: 1 },
    { id: 55, t: "Library date", h: "Pick a section at random, each find the oddest book in it and read the best page aloud.", w: "out", c: 0 },
    { id: 56, t: "Night walk with hot chocolate", h: "Walk somewhere quiet after dark with a flask and no destination.", w: "out", c: 0 },
    { id: 57, t: "Wine or beer tasting", h: "A local winery, brewery or shop tasting. Take notes like real critics.", w: "out", c: 2 },
    { id: 58, t: "Plant something together", h: "Buy a small plant or herbs and pot them. Name it after the day.", w: "out", c: 1 },
    { id: 59, t: "Coupon swap", h: "Each write three promises for the other (breakfast in bed, a back rub, a day off chores) and trade them.", w: "home", c: 0 },
    { id: 60, t: "Surprise date", h: "One of you plans everything and the other only gets told what to wear.", w: "out", c: 1 },
    { id: 61, t: "Fondue night", h: "Cheese first, chocolate after, and a long list of things to dip.", w: "home", c: 2 },
    { id: 62, t: "Order from the restaurant you've been saving", h: "Get the fancy place to deliver, set the table properly and dress up for it.", w: "home", c: 2 },
    { id: 63, t: "Cocktail (or mocktail) lab", h: "Buy what you need for three classic drinks, learn them from a video and name a new one after yourselves.", w: "home", c: 2 },
    { id: 64, t: "Follow an online cooking class", h: "Book a live class with an ingredient box and cook along together.", w: "home", c: 2 }
  ];
  var COST = ["Free", "Cheap", "Treat"];

  function pick(n) {
    var buf = new Uint32Array(1), limit = Math.floor(4294967296 / n) * n;
    do { crypto.getRandomValues(buf); } while (buf[0] >= limit);
    return buf[0] % n;
  }

  function matches(where, cost) {
    return IDEAS.filter(function (x) {
      return (where === "any" || x.w === where) && (cost === "any" || String(x.c) === cost);
    });
  }

  var whereEl = document.getElementById("where");
  var costEl = document.getElementById("cost");
  var goBtn = document.getElementById("go");
  var card = document.getElementById("idea");
  var titleEl = document.getElementById("idea-title");
  var howEl = document.getElementById("idea-how");
  var tagsEl = document.getElementById("idea-tags");
  var shareBtn = document.getElementById("share");
  var status = document.getElementById("status");
  var current = null;
  var lastId = null;

  function show(x) {
    current = x;
    lastId = x.id;
    titleEl.textContent = x.t;
    howEl.textContent = x.h;
    tagsEl.textContent = (x.w === "home" ? "At home" : "Out") + " · " + COST[x.c];
    card.hidden = false;
    shareBtn.hidden = false;
    status.textContent = "";
  }

  function next() {
    var list = matches(whereEl.value, costEl.value);
    if (list.length > 1) list = list.filter(function (x) { return x.id !== lastId; });
    if (!list.length) { status.textContent = "No ideas match. Try another budget."; return; }
    show(list[pick(list.length)]);
    if (history.replaceState) history.replaceState(null, "", location.pathname + location.search);
  }

  function share() {
    if (!current) return;
    var url = location.origin + location.pathname + "#idea-" + current.id;
    var text = "Date night idea: " + current.t;
    if (navigator.share) {
      navigator.share({ title: text, text: text, url: url }).catch(function () {});
      return;
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text + " " + url).then(function () {
        status.textContent = "Link copied.";
      }, function () { status.textContent = url; });
    } else {
      status.textContent = url;
    }
  }

  goBtn.addEventListener("click", next);
  shareBtn.addEventListener("click", share);

  // A shared link (#idea-12) opens on that idea.
  var m = location.hash.match(/^#idea-(\d+)$/);
  if (m) {
    var found = IDEAS.filter(function (x) { return x.id === Number(m[1]); })[0];
    if (found) show(found);
  }
  document.getElementById("count").textContent = IDEAS.length;
})();
