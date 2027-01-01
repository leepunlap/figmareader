window.RefApp = window.RefApp || {};
(function (R) {
  const STRINGS = {
    'tab.home': { 'zh-HK': '首頁', en: 'Home' },
    'tab.discover': { 'zh-HK': '發現', en: 'Discover' },
    'tab.task': { 'zh-HK': '任務', en: 'Tasks' },
    'tab.me': { 'zh-HK': '我的', en: 'Me' },
    'nav.directory': { 'zh-HK': '目錄', en: 'Hub' },
    'nav.back': { 'zh-HK': '返回', en: 'Back' },
    'nav.close': { 'zh-HK': '關閉', en: 'Close' },
    'nav.cancel': { 'zh-HK': '取消', en: 'Cancel' },
    'nav.confirm': { 'zh-HK': '確定', en: 'Confirm' },
    'nav.save': { 'zh-HK': '儲存', en: 'Save' },
    'nav.home': { 'zh-HK': '首頁', en: 'Home' },
    'common.switchRole': { 'zh-HK': '切換角色', en: 'Switch role' },
    'common.all': { 'zh-HK': '全部', en: 'All' },
    'helper.today': { 'zh-HK': '今日', en: "Today's plan" },
    'helper.schedule': { 'zh-HK': '日程', en: 'Schedule' },
    'helper.leave': { 'zh-HK': '放假', en: 'Leave' },
    'helper.log': { 'zh-HK': '記錄', en: 'Child log' },
    'helper.breastfeed': { 'zh-HK': '埋身餵哺', en: 'Breastfeed' },
    'helper.bottle': { 'zh-HK': '樽餵', en: 'Bottle' },
    'helper.pump': { 'zh-HK': '泵奶', en: 'Pump' },
    'helper.sleep': { 'zh-HK': '睡眠', en: 'Sleep' },
    'helper.nappy': { 'zh-HK': '尿片', en: 'Nappy' },
    'helper.temp': { 'zh-HK': '體溫', en: 'Temp' },
    'helper.medicine': { 'zh-HK': '藥物', en: 'Medicine' },
    'helper.growth': { 'zh-HK': '生長', en: 'Growth' }
  };

  R.STATUS_META = {
    collecting: { label: '待整理', cls: 'st-collecting' },
    planned: { label: '評估中', cls: 'st-planned' },
    building: { label: '決定做', cls: 'st-building' },
    live: { label: '已推出', cls: 'st-live' }
  };

  R.t = function (key, vars) {
    const lang = (R.state && R.state.lang) || 'zh-HK';
    const entry = STRINGS[key];
    let s = entry ? (entry[lang] || entry['zh-HK']) : key;
    if (vars) {
      Object.keys(vars).forEach(k => { s = s.replace('{' + k + '}', String(vars[k])); });
    }
    return s;
  };

  R.pick = function (zh, en) {
    const lang = (R.state && R.state.lang) || 'zh-HK';
    return lang === 'en' ? (en != null ? en : zh) : zh;
  };

  R.standardReluctanceHint = '唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。';
R.supportiveHint = '呢個唔係通用答案嘅硬指標，只係溫和嘅鼓勵方向：先放慢節奏，觀察小朋友今日嘅心情同精力，等一等、陪佢睇，或者轉做佢而家有興趣嘅小遊戲。今日唔想玩都冇問題，改天再一齊試過就得。';
})(window.RefApp);
