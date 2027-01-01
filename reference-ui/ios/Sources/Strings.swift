import Foundation

enum Lang: String {
    case zhHK = "zh-HK"
    case en = "en"
}

enum L {
    static let entries: [String: [Lang: String]] = [
        "tab.home": [.zhHK: "首頁", .en: "Home"],
        "tab.discover": [.zhHK: "發現", .en: "Discover"],
        "tab.task": [.zhHK: "任務", .en: "Tasks"],
        "tab.me": [.zhHK: "我的", .en: "Me"],
        "common.back": [.zhHK: "返回", .en: "Back"],
        "common.home": [.zhHK: "首頁", .en: "Home"],
        "common.directory": [.zhHK: "目錄", .en: "Directory"],
        "common.save": [.zhHK: "儲存", .en: "Save"],
        "common.cancel": [.zhHK: "取消", .en: "Cancel"],
        "common.close": [.zhHK: "關閉", .en: "Close"],
        "common.confirm": [.zhHK: "確認", .en: "Confirm"],
        "common.next": [.zhHK: "下一步", .en: "Next"],
        "common.apply": [.zhHK: "套用", .en: "Apply"],
        "common.resetFilter": [.zhHK: "清除篩選", .en: "Clear filters"],
        "helper.todayPlan": [.zhHK: "今日安排", .en: "Today's plan"],
        "helper.today": [.zhHK: "今日", .en: "Today"],
        "helper.days7": [.zhHK: "7 天", .en: "7 days"],
        "helper.days30": [.zhHK: "30 天", .en: "30 days"],
        "helper.done": [.zhHK: "完成", .en: "Done"],
        "helper.log": [.zhHK: "記錄", .en: "Log"],
        "helper.leave": [.zhHK: "放假", .en: "Leave"],
        "helper.family": [.zhHK: "家庭", .en: "Family"],
        "helper.whichChild": [.zhHK: "邊個小朋友", .en: "Which child"],
        "helper.savedBanner": [.zhHK: "已儲存 — 家長喺小朋友紀錄睇到", .en: "Saved — visible to parents in Child log"],
        "log.breastfeed": [.zhHK: "親餵", .en: "Breastfeed"],
        "log.bottle": [.zhHK: "樽餵", .en: "Bottle"],
        "log.pump": [.zhHK: "泵奶", .en: "Pump"],
        "log.sleep": [.zhHK: "睡眠", .en: "Sleep"],
        "log.nappy": [.zhHK: "尿片", .en: "Nappy"],
        "log.temp": [.zhHK: "體溫", .en: "Temp"],
        "log.medicine": [.zhHK: "藥物", .en: "Medicine"],
        "log.growth": [.zhHK: "生長", .en: "Growth"],
        "wishes.title": [.zhHK: "改善意見", .en: "Feedback"],
        "wishes.all": [.zhHK: "全部意見", .en: "All ideas"],
        "wishes.newFeature": [.zhHK: "新增功能", .en: "New features"],
        "wishes.change": [.zhHK: "改善現有功能", .en: "Improvements"],
        "wishes.formNew": [.zhHK: "新功能", .en: "New feature"],
        "wishes.formChange": [.zhHK: "改善現有功能", .en: "Improvement"]
    ]

    static func t(_ key: String, lang: Lang) -> String {
        entries[key]?[lang] ?? key
    }
}
