package com.aimeee.refui.i18n

enum class Lang(val code: String) {
    zhHK("zh-HK"),
    en("en");

    companion object {
        fun fromCode(code: String): Lang = if (code == "en") en else zhHK
    }
}

object Strings {
    private val zh: Map<String, String> = mapOf(
        "tab.home" to "首頁",
        "tab.discover" to "發現",
        "tab.tasks" to "任務",
        "tab.me" to "我的",
        "common.back" to "返回",
        "common.home" to "首頁",
        "common.next" to "下一步",
        "common.save" to "儲存",
        "common.cancel" to "取消",
        "common.confirm" to "確定",
        "common.close" to "關閉",
        "common.search" to "搜尋課程、活動、學校",
        "hub.title" to "目錄",
        "helper.todayPlan" to "今日安排",
        "helper.done" to "已完成",
        "helper.todo" to "待完成",
        "helper.today" to "今日",
        "helper.7days" to "7 天",
        "helper.30days" to "30 天",
        "helper.leave" to "放假",
        "helper.family" to "家庭",
        "helper.childLog" to "小朋友紀錄",
        "helper.schedule" to "日程",
        "helper.breastfeed" to "埋身餵奶",
        "helper.bottle" to "樽餵",
        "helper.pump" to "泵奶",
        "helper.sleep" to "睡眠",
        "helper.nappy" to "尿片",
        "helper.temp" to "體溫",
        "helper.medicine" to "藥物",
        "helper.growth" to "生長",
        "helper.save" to "儲存紀錄",
        "helper.whichChild" to "邊個小朋友",
        "helper.saved" to "已儲存，家長可以喺小朋友紀錄睇到",
        "chat.consentTitle" to "私隱政策聲明",
        "chat.consentCheck" to "我已閱讀並同意私隱政策聲明",
        "chat.consentAgree" to "同意並開始",
        "chat.consentLater" to "暫不",
        "chat.pick" to "選擇AI",
        "chat.start" to "開始傾計",
        "chat.skip" to "直接同 Aimeee 傾"
    )

    private val en: Map<String, String> = mapOf(
        "tab.home" to "Home",
        "tab.discover" to "Discover",
        "tab.tasks" to "Tasks",
        "tab.me" to "Me",
        "common.back" to "Back",
        "common.home" to "Home",
        "common.next" to "Next",
        "common.save" to "Save",
        "common.cancel" to "Cancel",
        "common.confirm" to "Confirm",
        "common.close" to "Close",
        "common.search" to "Search courses, activities, schools",
        "hub.title" to "Directory",
        "helper.todayPlan" to "Today's plan",
        "helper.done" to "Done",
        "helper.todo" to "To do",
        "helper.today" to "Today",
        "helper.7days" to "7 days",
        "helper.30days" to "30 days",
        "helper.leave" to "Leave",
        "helper.family" to "Family",
        "helper.childLog" to "Child log",
        "helper.schedule" to "Schedule",
        "helper.breastfeed" to "Breastfeed",
        "helper.bottle" to "Bottle",
        "helper.pump" to "Pump",
        "helper.sleep" to "Sleep",
        "helper.nappy" to "Nappy",
        "helper.temp" to "Temp",
        "helper.medicine" to "Medicine",
        "helper.growth" to "Growth",
        "helper.save" to "Save",
        "helper.whichChild" to "Which child",
        "helper.saved" to "Saved — visible to parents in Child log",
        "chat.consentTitle" to "Privacy Policy Statement",
        "chat.consentCheck" to "I have read and agree to the Privacy Policy Statement",
        "chat.consentAgree" to "Agree & start",
        "chat.consentLater" to "Not now",
        "chat.pick" to "Choose AI",
        "chat.start" to "Start chatting",
        "chat.skip" to "Chat with Aimeee directly"
    )

    fun t(key: String, lang: Lang): String {
        val map = if (lang == Lang.en) en else zh
        return map[key] ?: zh[key] ?: key
    }
}

fun t(key: String, lang: Lang): String = Strings.t(key, lang)
