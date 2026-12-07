const fs = require('fs');
const path = require('path');
const { ALL_YEAR_FESTIVALS } = require('../festivalMasterData');

const FESTIVAL_META = {
  new_year_day: {
    icon: '🎆',
    shortLabel: 'New Year',
    gradient: 'from-indigo-900 via-purple-800 to-slate-900',
    keywords: ['cake', 'chocolate', 'dairy milk', 'biscuit', 'snack', 'chips', 'soft drink', 'coke', 'pepsi', 'sprite', 'butter', 'cheese', 'egg', 'dry fruit', 'cashew', 'badam']
  },
  bhogi_festival: {
    icon: '🔥',
    shortLabel: 'Bhogi',
    gradient: 'from-amber-800 via-orange-700 to-stone-900',
    keywords: ['vellam', 'jaggery', 'rice', 'ponni', 'raw rice', 'oil', 'gingelly', 'surf', 'harpic', 'lizol', 'cleaner', 'broom', 'agarbatti', 'camphor', 'pooja']
  },
  pongal_harvest: {
    icon: '🌾',
    shortLabel: 'Thai Pongal',
    gradient: 'from-emerald-800 via-teal-700 to-amber-700',
    keywords: ['raw rice', 'pacharisi', 'ponni', 'vellam', 'jaggery', 'ghee', 'cashew', 'raisin', 'cardamom', 'elakkai', 'moong', 'paruppu', 'sugar', 'milk', 'butter', 'gingelly', 'oil']
  },
  mattu_kanum_pongal: {
    icon: '🐄',
    shortLabel: 'Mattu Pongal',
    gradient: 'from-teal-800 via-emerald-700 to-lime-700',
    keywords: ['curd', 'milk', 'egg', 'batter', 'idli', 'rice', 'vellam', 'snacks', 'chips', 'soft drink', 'juice', 'ice cream', 'banana']
  },
  republic_day_sale: {
    icon: '🇮🇳',
    shortLabel: 'Republic Sale',
    gradient: 'from-orange-700 via-emerald-800 to-slate-900',
    keywords: ['rice', 'oil', 'surf', 'ariel', 'soap', 'biscuit', 'tea', 'coffee', 'chocolate', 'snacks', 'juice']
  },
  thai_poosam: {
    icon: '🔱',
    shortLabel: 'Thai Poosam',
    gradient: 'from-amber-700 via-orange-700 to-rose-800',
    keywords: ['ghee', 'viboothi', 'camphor', 'karpooram', 'agarbatti', 'pooja', 'deepam', 'oil', 'milk', 'panchamirtham', 'honey', 'dates', 'banana', 'sugar', 'vellam']
  },
  valentines_snack_week: {
    icon: '💝',
    shortLabel: 'Treats Week',
    gradient: 'from-rose-700 via-pink-600 to-red-700',
    keywords: ['chocolate', 'dairy milk', 'kitkat', 'ferrero', 'cake', 'biscuit', 'dark fantasy', 'oreo', 'ice cream', 'juice', 'perfume', 'deo']
  },
  maha_shivaratri: {
    icon: '🕉️',
    shortLabel: 'Shivaratri',
    gradient: 'from-slate-900 via-indigo-900 to-purple-900',
    keywords: ['milk', 'curd', 'honey', 'ghee', 'agarbatti', 'camphor', 'pooja', 'dates', 'badam', 'cashew', 'groundnut', 'pottukadalai', 'tea', 'coffee', 'fruit']
  },
  thai_masi_weddings: {
    icon: '💐',
    shortLabel: 'Muhurtham',
    gradient: 'from-rose-800 via-amber-700 to-orange-800',
    keywords: ['rice', 'basmati', 'ghee', 'oil', 'sunflower', 'sugar', 'egg', 'curd', 'milk', 'paruppu', 'dhall', 'cashew', 'badam', 'masala']
  },
  holi_festival: {
    icon: '🎨',
    shortLabel: 'Holi Deals',
    gradient: 'from-fuchsia-700 via-purple-600 to-amber-600',
    keywords: ['juice', 'maaza', 'frooti', 'cold drink', 'chips', 'snacks', 'sweets', 'sugar', 'ghee', 'soap', 'shampoo', 'face wash', 'lotion']
  },
  ugadi_telugu_new_year: {
    icon: '🥭',
    shortLabel: 'Ugadi',
    gradient: 'from-amber-700 via-lime-700 to-emerald-800',
    keywords: ['jaggery', 'vellam', 'tamarind', 'puli', 'raw rice', 'chana', 'dhall', 'ghee', 'oil', 'masala', 'pooja', 'mango']
  },
  easter_good_friday: {
    icon: '🐣',
    shortLabel: 'Easter',
    gradient: 'from-violet-800 via-indigo-700 to-sky-700',
    keywords: ['egg', 'cake', 'chocolate', 'butter', 'maida', 'sugar', 'milk', 'bread', 'wine', 'juice', 'biscuit', 'masala']
  },
  panguni_uthiram: {
    icon: '🌸',
    shortLabel: 'Panguni Uthiram',
    gradient: 'from-orange-700 via-rose-700 to-amber-700',
    keywords: ['viboothi', 'camphor', 'agarbatti', 'pooja', 'deepam', 'oil', 'milk', 'jaggery', 'pacharisi', 'ghee', 'juice']
  },
  tamil_new_year: {
    icon: '🌿',
    shortLabel: 'Puthandu',
    gradient: 'from-emerald-800 via-green-700 to-amber-700',
    keywords: ['rice', 'jaggery', 'vellam', 'paruppu', 'ghee', 'appalam', 'papad', 'cashew', 'raisin', 'cardamom', 'milk', 'pooja', 'camphor']
  },
  chithirai_thiruvizha: {
    icon: '👑',
    shortLabel: 'Chithirai',
    gradient: 'from-amber-800 via-red-700 to-orange-700',
    keywords: ['buttermilk', 'lassi', 'juice', 'rose milk', 'badam', 'rice', 'oil', 'pooja', 'agarbatti', 'camphor', 'ice cream', 'water']
  },
  summer_cool_beverage_surge: {
    icon: '☀️',
    shortLabel: 'Summer Cool',
    gradient: 'from-orange-600 via-amber-600 to-cyan-700',
    keywords: ['juice', 'maaza', 'frooti', 'slice', 'sprite', 'coke', 'pepsi', 'bovonto', 'lassi', 'buttermilk', 'ice cream', 'tang', 'rasna', 'glucon', 'glucose', 'nannari', 'sharbat', 'curd', 'talc']
  },
  mariamman_koozh_thiruvizha: {
    icon: '🏛️',
    shortLabel: 'Thiruvizha',
    gradient: 'from-red-800 via-orange-700 to-amber-700',
    keywords: ['ragi', 'kambu', 'curd', 'buttermilk', 'onion', 'chilli', 'salt', 'pooja', 'camphor', 'manjal', 'turmeric', 'lemon', 'neem']
  },
  bakrid_eid: {
    icon: '🌙',
    shortLabel: 'Bakrid Feast',
    gradient: 'from-emerald-900 via-teal-800 to-cyan-900',
    keywords: ['basmati', 'biryani', 'biriyani', 'ghee', 'oil', 'cashew', 'badam', 'dates', 'vermicelli', 'semia', 'cardamom', 'clove', 'cinnamon', 'masala', 'milk', 'curd', 'sugar']
  },
  school_reopening_rush: {
    icon: '🎒',
    shortLabel: 'Back to School',
    gradient: 'from-blue-800 via-indigo-700 to-emerald-700',
    keywords: ['note', 'notebook', 'pen', 'pencil', 'eraser', 'sharpener', 'scale', 'crayons', 'tiffin', 'bottle', 'biscuit', 'horlicks', 'boost', 'noodle', 'jam', 'bread']
  },
  aadi_month_kickoff: {
    icon: '🪔',
    shortLabel: 'Aadi 1st',
    gradient: 'from-amber-800 via-orange-700 to-rose-800',
    keywords: ['sesame', 'gingelly', 'vellam', 'jaggery', 'thengai', 'coconut', 'pottukadalai', 'rice', 'ghee', 'pooja', 'agarbatti', 'camphor']
  },
  aadi_velli_pooja: {
    icon: '🌺',
    shortLabel: 'Aadi Velli',
    gradient: 'from-rose-800 via-red-700 to-amber-700',
    keywords: ['deepam', 'dheepam', 'oil', 'camphor', 'agarbatti', 'kumkum', 'manjal', 'turmeric', 'milk', 'sugar', 'ghee', 'pooja', 'sambrani', 'lemon']
  },
  aadi_18_perukku: {
    icon: '🌊',
    shortLabel: 'Aadi 18',
    gradient: 'from-cyan-800 via-teal-700 to-emerald-800',
    keywords: ['rice', 'ponni', 'tamarind', 'puli', 'lemon', 'curd', 'coconut', 'groundnut', 'sesame', 'vellam', 'appalam', 'ghee', 'mustard', 'curry']
  },
  independence_day_sale: {
    icon: '🇮🇳',
    shortLabel: 'Freedom Sale',
    gradient: 'from-orange-700 via-emerald-800 to-indigo-900',
    keywords: ['rice', 'oil', 'biscuit', 'chocolate', 'chips', 'surf', 'soap', 'tea', 'coffee', 'noodle', 'sweets']
  },
  onam_sadhya: {
    icon: '🚤',
    shortLabel: 'Onam Sadhya',
    gradient: 'from-emerald-800 via-lime-700 to-amber-600',
    keywords: ['matta', 'rice', 'ghee', 'vellam', 'jaggery', 'cashew', 'raisin', 'cardamom', 'paruppu', 'coconut', 'chips', 'pappadam', 'payasam', 'curd', 'pickle']
  },
  varalakshmi_vratham: {
    icon: '🪷',
    shortLabel: 'Varalakshmi',
    gradient: 'from-pink-800 via-rose-700 to-amber-700',
    keywords: ['pooja', 'camphor', 'agarbatti', 'manjal', 'kumkum', 'ghee', 'vellam', 'paruppu', 'chana', 'sundal', 'rice', 'deepam', 'oil', 'dhoop']
  },
  krishna_jayanthi: {
    icon: '🦚',
    shortLabel: 'Gokulashtami',
    gradient: 'from-indigo-800 via-sky-700 to-amber-600',
    keywords: ['butter', 'curd', 'milk', 'aval', 'poha', 'murukku', 'seedai', 'vellam', 'ghee', 'rice flour', 'besan', 'oil', 'pooja', 'camphor']
  },
  vinayakar_chaturthi: {
    icon: '🐘',
    shortLabel: 'Vinayakar',
    gradient: 'from-orange-700 via-amber-700 to-red-800',
    keywords: ['vellam', 'jaggery', 'rice flour', 'mavu', 'chana', 'sundal', 'sesame', 'coconut', 'ghee', 'pooja', 'camphor', 'agarbatti', 'sambrani', 'deepam']
  },
  navaratri_sundal_days: {
    icon: '🌼',
    shortLabel: 'Navaratri',
    gradient: 'from-purple-800 via-fuchsia-700 to-amber-600',
    keywords: ['chana', 'channa', 'sundal', 'peas', 'moong', 'pachai', 'kadalai', 'groundnut', 'coconut', 'mustard', 'chilli', 'pooja', 'agarbatti', 'camphor']
  },
  ayudha_pooja: {
    icon: '🛠️',
    shortLabel: 'Ayudha Pooja',
    gradient: 'from-amber-800 via-orange-700 to-rose-700',
    keywords: ['pori', 'pottukadalai', 'vellam', 'jaggery', 'groundnut', 'lemon', 'camphor', 'agarbatti', 'sambrani', 'deepam', 'pooja', 'sweets', 'notebook', 'pen']
  },
  deepavali: {
    icon: '✨',
    shortLabel: 'Deepavali',
    gradient: 'from-purple-900 via-rose-800 to-amber-700',
    keywords: ['ghee', 'oil', 'sunflower', 'gingelly', 'maida', 'besan', 'rava', 'sugar', 'vellam', 'cashew', 'badam', 'raisin', 'gulab jamun', 'chocolate', 'sweets', 'halwa', 'soan papdi']
  },
  karthigai_deepam: {
    icon: '🪔',
    shortLabel: 'Karthigai',
    gradient: 'from-amber-800 via-orange-700 to-red-800',
    keywords: ['deepam', 'dheepam', 'lamp', 'oil', 'gingelly', 'sesame', 'idhayam', 'ghee', 'batter', 'idli', 'dosa', 'sugar', 'vellam', 'jaggery', 'pori', 'aval', 'vilakku', 'agal', 'wicks', 'thiri', 'camphor', 'karpooram', 'match', 'agarbatti', 'pooja']
  },
  margazhi_temple_month: {
    icon: '🛕',
    shortLabel: 'Margazhi',
    gradient: 'from-indigo-900 via-amber-800 to-orange-800',
    keywords: ['pacharisi', 'raw rice', 'ponni', 'moong', 'paasi', 'paruppu', 'pepper', 'milagu', 'cumin', 'jeera', 'seeragam', 'ghee', 'cashew', 'deepam', 'dheepam', 'oil', 'camphor', 'karpooram', 'agarbatti', 'pooja', 'vellam']
  },
  christmas_newyear: {
    icon: '🎄',
    shortLabel: 'Christmas',
    gradient: 'from-red-800 via-emerald-800 to-rose-900',
    keywords: ['cake', 'plum cake', 'butter', 'cream', 'maida', 'sugar', 'chocolate', 'dairy milk', 'kitkat', 'ferrero', 'cashew', 'raisin', 'badam', 'soft drink', 'coke', 'pepsi', 'sprite', 'juice', 'biscuit', 'egg', 'ice cream']
  }
};

const normalized = ALL_YEAR_FESTIVALS
  .filter(f => f.id !== 'payday_cycle')
  .map(f => {
    const meta = FESTIVAL_META[f.id] || {
      icon: '🎉',
      shortLabel: f.name.split(' ')[0],
      gradient: 'from-emerald-800 via-teal-700 to-amber-700',
      keywords: ['rice', 'oil', 'ghee', 'sugar', 'masala', 'pooja']
    };
    const dates = {};
    for (const yr of ['2025', '2026', '2027', '2028']) {
      const entry = f.datesByYear && f.datesByYear[yr];
      if (entry && entry.date && /^\d{4}-\d{2}-\d{2}$/.test(entry.date)) {
        dates[yr] = {
          date: entry.date,
          start: (entry.window && entry.window.start) || entry.date,
          end: (entry.window && entry.window.end) || entry.date,
          cutoff: entry.cutoff || null
        };
      }
    }
    return {
      id: f.id,
      name: f.name,
      tamilName: f.tamilName,
      shortLabel: meta.shortLabel,
      icon: meta.icon,
      gradient: meta.gradient,
      tier: f.tier,
      rule: f.calendarRule,
      surgePercent: f.surgePercent,
      description: f.description,
      stockingAdvice: f.stockingAdvice,
      keyCategories: f.keyCategories || [],
      keywords: meta.keywords,
      dates
    };
  });

const outJs = `/**
 * RANI HYPER MARKET — SEQUENTIAL AUTOMATIC FESTIVAL ENGINE
 * Auto-rotates sequentially across 33 Tamil Nadu & National festivals using real calendar dates (2025-2028+).
 * Zero manual editing needed when a festival ends — automatically advances to the next upcoming festival.
 */
(function (root) {
  const RANI_FESTIVAL_SEQUENCE = ${JSON.stringify(normalized, null, 2)};

  function toYmdLocal(d) {
    const dt = (d instanceof Date) ? d : new Date(d || Date.now());
    const y = dt.getFullYear();
    const m = String(dt.getMonth() + 1).padStart(2, '0');
    const day = String(dt.getDate()).padStart(2, '0');
    return y + '-' + m + '-' + day;
  }

  function parseYmdUtcMs(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return 0;
    return Date.UTC(parts[0], parts[1] - 1, parts[2]);
  }

  function formatDisplayDate(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return ymd;
    const dt = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
    return dt.toLocaleDateString('en-IN', {
      weekday: 'long',
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      timeZone: 'UTC'
    });
  }

  function formatShortDate(ymd) {
    const parts = String(ymd || '').split('-').map(Number);
    if (parts.length !== 3) return ymd;
    const dt = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
    return dt.toLocaleDateString('en-IN', {
      month: 'short',
      day: 'numeric',
      timeZone: 'UTC'
    });
  }

  function getDateSpecForYear(fest, yearNum) {
    const yrStr = String(yearNum);
    if (fest.dates && fest.dates[yrStr]) {
      return fest.dates[yrStr];
    }
    // Extrapolate gracefully beyond 2028 by mapping 2028 dates onto target year
    const base = fest.dates && (fest.dates['2028'] || fest.dates['2026']);
    if (!base) return null;
    const replaceYear = (s) => yrStr + s.slice(4);
    return {
      date: replaceYear(base.date),
      start: replaceYear(base.start),
      end: replaceYear(base.end),
      cutoff: base.cutoff ? replaceYear(base.cutoff) : null
    };
  }

  function resolvePreviewDate(dateInput) {
    if (dateInput) return toYmdLocal(dateInput);
    if (typeof window !== 'undefined' && window.location && window.location.search) {
      try {
        const qp = new URLSearchParams(window.location.search).get('festivalDate');
        if (qp && /^\\d{4}-\\d{2}-\\d{2}$/.test(qp)) return qp;
      } catch (e) {}
    }
    return toYmdLocal(new Date());
  }

  function buildTimeline(centerYear) {
    const events = [];
    for (const yr of [centerYear - 1, centerYear, centerYear + 1]) {
      for (const f of RANI_FESTIVAL_SEQUENCE) {
        const spec = getDateSpecForYear(f, yr);
        if (!spec) continue;
        events.push({
          festival: f,
          year: yr,
          date: spec.date,
          start: spec.start,
          end: spec.end,
          cutoff: spec.cutoff
        });
      }
    }
    events.sort((a, b) => a.date.localeCompare(b.date));
    return events;
  }

  function getActiveFestival(dateInput) {
    const todayStr = resolvePreviewDate(dateInput);
    const todayMs = parseYmdUtcMs(todayStr);
    const yearNum = Number(todayStr.slice(0, 4)) || new Date().getFullYear();
    const timeline = buildTimeline(yearNum);

    // Pick first festival whose celebration window has not finished yet (end >= today)
    // Prefer currently LIVE festival if multiple windows overlap, otherwise nearest upcoming
    const nonExpired = timeline.filter(ev => ev.end >= todayStr);
    const liveMatches = nonExpired.filter(ev => todayStr >= ev.start && todayStr <= ev.end);
    const chosen = liveMatches.length > 0 ? liveMatches[0] : (nonExpired[0] || timeline[timeline.length - 1]);

    const chosenIdx = timeline.indexOf(chosen);
    const upcomingSequence = timeline.slice(chosenIdx, chosenIdx + 4).map(ev => {
      const diffDays = Math.round((parseYmdUtcMs(ev.date) - todayMs) / 86400000);
      return {
        ...ev.festival,
        date: ev.date,
        start: ev.start,
        end: ev.end,
        shortDate: formatShortDate(ev.date),
        formattedDate: formatDisplayDate(ev.date),
        isLive: todayStr >= ev.start && todayStr <= ev.end,
        daysUntil: diffDays
      };
    });

    const active = upcomingSequence[0];
    const nextUp = upcomingSequence[1] || active;
    let countdownText = '';
    if (active.daysUntil === 0) countdownText = 'Celebration Today!';
    else if (active.isLive && active.daysUntil > 0) countdownText = 'Live Now • Main Day in ' + active.daysUntil + 'd';
    else if (active.isLive) countdownText = 'Live Festival Week';
    else if (active.daysUntil === 1) countdownText = 'Tomorrow!';
    else countdownText = 'In ' + active.daysUntil + ' Days';

    return {
      todayStr,
      active,
      nextUp,
      countdownText,
      upcomingSequence,
      allFestivals: RANI_FESTIVAL_SEQUENCE
    };
  }

  const api = {
    RANI_FESTIVAL_SEQUENCE,
    getActiveFestival,
    formatDisplayDate,
    formatShortDate
  };

  if (typeof window !== 'undefined') {
    window.RaniFestivalEngine = api;
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
`;

fs.writeFileSync(path.join(__dirname, '..', 'festival_schedule.js'), outJs, 'utf8');
fs.writeFileSync(path.join(__dirname, '..', 'public', 'festival_schedule.js'), outJs, 'utf8');
console.log('Generated festival_schedule.js cleanly (' + normalized.length + ' festivals)');
