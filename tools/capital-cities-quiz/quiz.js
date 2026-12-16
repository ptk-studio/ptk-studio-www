// Capital cities quiz: plain JS, no storage, no network, no cookies.
// Left out on purpose: countries with split, disputed or recently moved capitals, and city-states named like their capital.
(function () {
  var DATA = {
    europe: [
      ["Albania", "Tirana"], ["Andorra", "Andorra la Vella"], ["Austria", "Vienna"], ["Belarus", "Minsk"],
      ["Belgium", "Brussels"], ["Bosnia and Herzegovina", "Sarajevo"], ["Bulgaria", "Sofia"], ["Croatia", "Zagreb"],
      ["Cyprus", "Nicosia"], ["Czechia", "Prague"], ["Denmark", "Copenhagen"], ["Estonia", "Tallinn"],
      ["Finland", "Helsinki"], ["France", "Paris"], ["Germany", "Berlin"], ["Greece", "Athens"],
      ["Hungary", "Budapest"], ["Iceland", "Reykjavík"], ["Ireland", "Dublin"], ["Italy", "Rome"],
      ["Latvia", "Riga"], ["Liechtenstein", "Vaduz"], ["Lithuania", "Vilnius"], ["Luxembourg", "Luxembourg"],
      ["Malta", "Valletta"], ["Moldova", "Chișinău"], ["Montenegro", "Podgorica"], ["Netherlands", "Amsterdam"],
      ["North Macedonia", "Skopje"], ["Norway", "Oslo"], ["Poland", "Warsaw"], ["Portugal", "Lisbon"],
      ["Romania", "Bucharest"], ["Russia", "Moscow"], ["San Marino", "San Marino"], ["Serbia", "Belgrade"],
      ["Slovakia", "Bratislava"], ["Slovenia", "Ljubljana"], ["Spain", "Madrid"], ["Sweden", "Stockholm"],
      ["Switzerland", "Bern"], ["Ukraine", "Kyiv"], ["United Kingdom", "London"]
    ],
    asia: [
      ["Afghanistan", "Kabul"], ["Armenia", "Yerevan"], ["Azerbaijan", "Baku"], ["Bahrain", "Manama"],
      ["Bangladesh", "Dhaka"], ["Bhutan", "Thimphu"], ["Brunei", "Bandar Seri Begawan"], ["Cambodia", "Phnom Penh"],
      ["China", "Beijing"], ["Georgia", "Tbilisi"], ["India", "New Delhi"], ["Iran", "Tehran"],
      ["Iraq", "Baghdad"], ["Japan", "Tokyo"], ["Jordan", "Amman"], ["Kazakhstan", "Astana"],
      ["Kuwait", "Kuwait City"], ["Kyrgyzstan", "Bishkek"], ["Laos", "Vientiane"], ["Lebanon", "Beirut"],
      ["Malaysia", "Kuala Lumpur"], ["Maldives", "Malé"], ["Mongolia", "Ulaanbaatar"], ["Myanmar", "Naypyidaw"],
      ["Nepal", "Kathmandu"], ["North Korea", "Pyongyang"], ["Oman", "Muscat"], ["Pakistan", "Islamabad"],
      ["Philippines", "Manila"], ["Qatar", "Doha"], ["Saudi Arabia", "Riyadh"], ["South Korea", "Seoul"],
      ["Sri Lanka", "Sri Jayawardenepura Kotte"], ["Syria", "Damascus"], ["Tajikistan", "Dushanbe"], ["Thailand", "Bangkok"],
      ["Timor-Leste", "Dili"], ["Turkey", "Ankara"], ["Turkmenistan", "Ashgabat"], ["United Arab Emirates", "Abu Dhabi"],
      ["Uzbekistan", "Tashkent"], ["Vietnam", "Hanoi"]
    ],
    africa: [
      ["Algeria", "Algiers"], ["Angola", "Luanda"], ["Benin", "Porto-Novo"], ["Botswana", "Gaborone"],
      ["Burkina Faso", "Ouagadougou"], ["Burundi", "Gitega"], ["Cabo Verde", "Praia"], ["Cameroon", "Yaoundé"],
      ["Central African Republic", "Bangui"], ["Chad", "N'Djamena"], ["Comoros", "Moroni"], ["DR Congo", "Kinshasa"],
      ["Republic of the Congo", "Brazzaville"], ["Côte d'Ivoire", "Yamoussoukro"], ["Djibouti", "Djibouti"], ["Egypt", "Cairo"],
      ["Eritrea", "Asmara"], ["Ethiopia", "Addis Ababa"], ["Gabon", "Libreville"], ["Gambia", "Banjul"],
      ["Ghana", "Accra"], ["Guinea", "Conakry"], ["Guinea-Bissau", "Bissau"], ["Kenya", "Nairobi"],
      ["Lesotho", "Maseru"], ["Liberia", "Monrovia"], ["Libya", "Tripoli"], ["Madagascar", "Antananarivo"],
      ["Malawi", "Lilongwe"], ["Mali", "Bamako"], ["Mauritania", "Nouakchott"], ["Mauritius", "Port Louis"],
      ["Morocco", "Rabat"], ["Mozambique", "Maputo"], ["Namibia", "Windhoek"], ["Niger", "Niamey"],
      ["Nigeria", "Abuja"], ["Rwanda", "Kigali"], ["São Tomé and Príncipe", "São Tomé"], ["Senegal", "Dakar"],
      ["Seychelles", "Victoria"], ["Sierra Leone", "Freetown"], ["Somalia", "Mogadishu"], ["South Sudan", "Juba"],
      ["Tanzania", "Dodoma"], ["Togo", "Lomé"], ["Tunisia", "Tunis"], ["Uganda", "Kampala"],
      ["Zambia", "Lusaka"], ["Zimbabwe", "Harare"]
    ],
    americas: [
      ["Antigua and Barbuda", "St. John's"], ["Argentina", "Buenos Aires"], ["Bahamas", "Nassau"], ["Barbados", "Bridgetown"],
      ["Belize", "Belmopan"], ["Brazil", "Brasília"], ["Canada", "Ottawa"], ["Chile", "Santiago"],
      ["Colombia", "Bogotá"], ["Costa Rica", "San José"], ["Cuba", "Havana"], ["Dominica", "Roseau"],
      ["Dominican Republic", "Santo Domingo"], ["Ecuador", "Quito"], ["El Salvador", "San Salvador"], ["Grenada", "St. George's"],
      ["Guatemala", "Guatemala City"], ["Guyana", "Georgetown"], ["Haiti", "Port-au-Prince"], ["Honduras", "Tegucigalpa"],
      ["Jamaica", "Kingston"], ["Mexico", "Mexico City"], ["Nicaragua", "Managua"], ["Panama", "Panama City"],
      ["Paraguay", "Asunción"], ["Peru", "Lima"], ["Saint Kitts and Nevis", "Basseterre"], ["Saint Lucia", "Castries"],
      ["Saint Vincent and the Grenadines", "Kingstown"], ["Suriname", "Paramaribo"], ["Trinidad and Tobago", "Port of Spain"], ["United States", "Washington, D.C."],
      ["Uruguay", "Montevideo"], ["Venezuela", "Caracas"]
    ],
    oceania: [
      ["Australia", "Canberra"], ["Fiji", "Suva"], ["Kiribati", "Tarawa"], ["Marshall Islands", "Majuro"],
      ["Micronesia", "Palikir"], ["New Zealand", "Wellington"], ["Palau", "Ngerulmud"], ["Papua New Guinea", "Port Moresby"],
      ["Samoa", "Apia"], ["Solomon Islands", "Honiara"], ["Tonga", "Nukuʻalofa"], ["Tuvalu", "Funafuti"],
      ["Vanuatu", "Port Vila"]
    ]
  };
  var REGION_NAME = { all: "the whole world", europe: "Europe", asia: "Asia", africa: "Africa", americas: "the Americas", oceania: "Oceania" };
  var LENGTH = 10, CHOICES = 4;

  function rnd(n) {
    var buf = new Uint32Array(1), limit = Math.floor(4294967296 / n) * n;
    do { crypto.getRandomValues(buf); } while (buf[0] >= limit);
    return buf[0] % n;
  }
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = rnd(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function pool(region) {
    if (region !== "all") return DATA[region].map(function (p) { return { c: p[0], k: p[1], r: region }; });
    var out = [];
    Object.keys(DATA).forEach(function (r) { out = out.concat(pool(r)); });
    return out;
  }

  // One round: LENGTH questions, each with CHOICES options drawn from the same region as the answer.
  function makeRound(region, mode) {
    var all = pool(region);
    return shuffle(all).slice(0, LENGTH).map(function (item) {
      var key = mode === "capital" ? "k" : "c";
      var same = pool(item.r).filter(function (x) { return x[key] !== item[key]; });
      var wrong = shuffle(same).slice(0, CHOICES - 1).map(function (x) { return x[key]; });
      return {
        prompt: mode === "capital" ? "What is the capital of " + item.c + "?" : item.k + " is the capital of which country?",
        answer: item[key],
        choices: shuffle(wrong.concat([item[key]])),
        item: item
      };
    });
  }

  var $ = function (id) { return document.getElementById(id); };
  var regionEl = $("region"), modeEl = $("mode"), startBtn = $("start");
  var quiz = $("quiz"), done = $("done"), progress = $("progress"), question = $("question");
  var choicesEl = $("choices"), feedback = $("feedback"), nextBtn = $("next");
  var round = [], at = 0, right = 0, missed = [], region = "all";

  function start() {
    region = regionEl.value;
    round = makeRound(region, modeEl.value);
    at = 0; right = 0; missed = [];
    done.hidden = true; quiz.hidden = false;
    ask();
    quiz.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  function ask() {
    var q = round[at];
    progress.textContent = "Question " + (at + 1) + " of " + round.length + " · " + right + " right";
    question.textContent = q.prompt;
    feedback.textContent = "";
    nextBtn.hidden = true;
    choicesEl.innerHTML = "";
    q.choices.forEach(function (text) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "btn"; b.textContent = text;
      b.addEventListener("click", function () { answer(b, text); });
      choicesEl.appendChild(b);
    });
    var first = choicesEl.querySelector("button");
    if (first && at > 0) first.focus();
  }

  function answer(btn, text) {
    var q = round[at];
    var buttons = choicesEl.querySelectorAll("button");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].disabled = true;
      if (buttons[i].textContent === q.answer) buttons[i].classList.add("right");
    }
    if (text === q.answer) {
      right++;
      feedback.textContent = "Right!";
    } else {
      btn.classList.add("wrong");
      feedback.textContent = "Not quite. It's " + q.answer + ".";
      missed.push(q.item);
    }
    progress.textContent = "Question " + (at + 1) + " of " + round.length + " · " + right + " right";
    nextBtn.textContent = at + 1 < round.length ? "Next question" : "See my score";
    nextBtn.hidden = false;
    nextBtn.focus();
  }

  function next() {
    at++;
    if (at < round.length) { ask(); return; }
    finish();
  }

  function verdict(n) {
    if (n === 10) return "Perfect. You could teach this.";
    if (n >= 8) return "Excellent. A proper globetrotter.";
    if (n >= 6) return "Good going. A few more and you've got it.";
    if (n >= 4) return "Not bad. Play again and the names start to stick.";
    return "Tough round. Try your home region first.";
  }

  function finish() {
    quiz.hidden = true; done.hidden = false;
    $("score").textContent = right + " / " + round.length;
    $("verdict").textContent = verdict(right);
    var ul = $("missed");
    ul.innerHTML = "";
    missed.forEach(function (m) {
      var li = document.createElement("li");
      li.textContent = m.c + ": " + m.k;
      ul.appendChild(li);
    });
    $("status").textContent = "";
    $("again").focus();
  }

  function share() {
    var url = location.origin + location.pathname;
    var text = "I got " + right + "/" + round.length + " on the Capital Cities Quiz (" + REGION_NAME[region] + "). Can you beat it?";
    var status = $("status");
    if (navigator.share) { navigator.share({ title: "Capital Cities Quiz", text: text, url: url }).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text + " " + url).then(function () { status.textContent = "Copied. Paste it anywhere."; },
        function () { status.textContent = text + " " + url; });
    } else {
      status.textContent = text + " " + url;
    }
  }

  startBtn.addEventListener("click", start);
  nextBtn.addEventListener("click", next);
  $("again").addEventListener("click", start);
  $("share").addEventListener("click", share);
})();
