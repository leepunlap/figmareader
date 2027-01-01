package com.aimeee.refui.state

import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.runtime.mutableStateOf
import com.aimeee.refui.data.*
import com.aimeee.refui.i18n.Lang
import com.aimeee.refui.nav.Router
import java.util.Calendar

data class VomitEntry(val id: String, val dayIndex: Int, val timeLabel: String, val level: String)
data class ChatMsg(
    val id: String,
    val fromUser: Boolean,
    val text: String,
    val cardTitle: String? = null,
    val cardRoute: String? = null
)
data class MemoryItem(val id: String, val title: String, val dateLabel: String, val note: String)
data class SimpleItem(val id: String, val title: String, val done: Boolean = false, val tag: String = "")
data class ChatSheetLine(val fromUser: Boolean, val text: String)

val LocalStore = staticCompositionLocalOf<AppStore> { error("AppStore not provided") }

class AppStore {
    var backStack = mutableStateOf(listOf("/proto/home"))
    val currentRoute: String get() = backStack.value.last()
    val currentEntry get() = Router.parseRoute(currentRoute)

    var roleId = mutableStateOf("parent")
    var lang = mutableStateOf(Lang.zhHK)
    var userTier = mutableStateOf("free")
    var selectedAdvisorId = mutableStateOf(FakeData.advisors.first().id)
    var aiConsentGiven = mutableStateOf(false)
    var loggedIn = mutableStateOf(true)
    var toast = mutableStateOf<String?>(null)
    private var toastSeq = 0
    private var idSeq = 100

    val childrenList = mutableStateOf(FakeData.children.toList())
    val profileName = mutableStateOf(FakeData.user.name)
    val familyCompletion = mutableStateOf(60)

    val wishesList = mutableStateOf(FakeData.wishes.toList())
    val votedIds = mutableStateOf(setOf<String>())
    val frozenOrder = mutableStateOf(listOf<String>())
    val draftTitle = mutableStateOf("")
    val draftDetail = mutableStateOf("")
    val draftKind = mutableStateOf("new_feature")
    val draftNamed = mutableStateOf(false)
    val wishThanks = mutableStateOf<WishesItem?>(null)

    val completedTaskDays = mutableStateOf(0)
    val taskReactions = mutableStateOf(mapOf<Pair<Int, Int>, Int>())
    val reluctantOpen = mutableStateOf(setOf<Int>())

    val babyLogs = mutableStateOf(FakeData.babyLogs.toList())
    val lastLoggedChildId = mutableStateOf("c3")

    val orders = mutableStateOf(FakeData.orders.toList())
    val voucherPreview = mutableStateOf(mapOf<String, String>())
    val lastCreatedOrderId = mutableStateOf("")
    val certificates = mutableStateOf(FakeData.certificates.toList())

    val starBalance = mutableStateOf(FakeData.starWallet.balance)
    val starBalanceNullDemo = mutableStateOf(FakeData.starWallet.balanceNullDemo)
    val starCheckedIn = mutableStateOf(false)
    val starLedger = mutableStateOf(FakeData.starLedger.toList())

    val rewardBalances = mutableStateOf(FakeData.rewardBalances.associate { it.childId to it.stars })
    val rewardTasks = mutableStateOf(FakeData.rewardTasks.toList())
    val rewardGifts = mutableStateOf(FakeData.rewardGifts.toList())

    val bankEntries = mutableStateOf(FakeData.bankEntries.toList())
    val savingsGoalHkd = 500

    val calendarEvents = mutableStateOf(FakeData.calendarEvents.toList())
    val sisJoined = mutableStateOf(false)
    val chores = mutableStateOf(
        listOf(
            SimpleItem("ch1", "執好客廳玩具"),
            SimpleItem("ch2", "洗小朋友餐盒", done = true),
            SimpleItem("ch3", "摺好晾衫")
        )
    )

    val notifPrefs = mutableStateOf(mapOf("活動提醒" to true, "每週摘要" to true, "安靜時段" to false))
    val privacyToggles = mutableStateOf(mapOf("個人化課程推薦" to true, "匿名使用數據改善服務" to false))
    val deletePending = mutableStateOf(false)
    val lastExport = mutableStateOf<String?>(null)
    val appearanceDark = mutableStateOf(false)
    val favoriteIds = mutableStateOf(listOf("cs1", "cs3", "ac1"))
    val documents = mutableStateOf(FakeData.documents.toList())

    val parentingBabyStage = mutableStateOf(false)
    val vomitLogs = mutableStateOf(seedVomitLogs())
    val kicksToday = mutableStateOf(3)
    val pregMoodLogged = mutableStateOf(false)
    val pregMoodLabel = mutableStateOf("平和")
    val vaccinesDone = mutableStateOf(setOf("出生", "1個月"))
    val milestonesList = mutableStateOf(
        listOf(
            SimpleItem("ms1", "第一次體檢完成", done = true, tag = "已做到"),
            SimpleItem("ms2", "12週產檢", done = true, tag = "已做到"),
            SimpleItem("ms3", "20週超聲波檢查", done = false, tag = "待安排")
        )
    )
    val prepItems = mutableStateOf(
        listOf(
            SimpleItem("pr1", "BB 衫褲 3 套", done = true),
            SimpleItem("pr2", "尿片 NB 碼一包", done = true),
            SimpleItem("pr3", "入院證件文件袋", done = false),
            SimpleItem("pr4", "媽媽哺乳巾", done = false)
        )
    )
    val todoItems = mutableStateOf(
        listOf(
            SimpleItem("td1", "預約產檢日期", done = true),
            SimpleItem("td2", "準備 BB 床褥", done = false),
            SimpleItem("td3", "整理待產包清單", done = false)
        )
    )
    val noticesRead = mutableStateOf(setOf("n1"))
    val mumLogSaved = mutableStateOf<String?>(null)

    val chatMessages = mutableStateOf(
        listOf(ChatMsg("m-init", fromUser = false, text = "Hello Agnes！今日想傾啲咩？我可以陪你睇課程、活動或者日常教養問題。"))
    )
    val likedIds = mutableStateOf(setOf<String>())
    val dislikedIds = mutableStateOf(setOf<String>())

    val helperDoneIds = mutableStateOf(setOf<String>())
    val driverDoneIds = mutableStateOf(setOf<String>())
    val driverArrivedIds = mutableStateOf(setOf<String>())
    val handoffReplies = mutableStateOf(mapOf<String, String>())
    val leaveMessages = mutableStateOf(listOf(ChatSheetLine(false, "Siti：想申請 1月7日至1月13日 放假探屋企人，麻煩你。"), ChatSheetLine(true, "收到，已經批咗，路上小心！")))

    fun nextId(prefix: String): String = "$prefix-${++idSeq}"

    fun showToast(msg: String) {
        toastSeq++
        toast.value = msg
    }

    fun pushRoute(path: String) {
        backStack.value = Router.push(backStack.value, path)
    }

    fun replaceRoute(path: String) {
        backStack.value = Router.replace(backStack.value, path)
    }

    fun popRoute() {
        backStack.value = Router.pop(backStack.value)
    }

    fun navigateRoot(path: String) {
        backStack.value = Router.navigateRoot(path)
    }

    fun goTab(route: String) {
        if (currentRoute.substringBefore('?') == route.substringBefore('?')) {
            navigateRoot(route)
        } else {
            pushRoute(route)
        }
    }

    fun setRole(id: String, navigate: Boolean = true) {
        val r = FakeData.roles.firstOrNull { it.id == id } ?: FakeData.roles.first()
        roleId.value = r.id
        lang.value = Lang.fromCode(r.defaultLang)
        if (navigate) navigateRoot(r.homeRoute)
    }

    fun roleObj(): RolesItem = FakeData.roles.firstOrNull { it.id == roleId.value } ?: FakeData.roles.first()

    fun voteWish(id: String) {
        val out = PureLogic.voteWishReducer(
            list = wishesList.value,
            votedIds = votedIds.value,
            frozenOrder = frozenOrder.value,
            id = id,
            sortByVotes = true,
            monthOnly = true
        )
        wishesList.value = out.list
        votedIds.value = out.votedIds
        frozenOrder.value = out.frozenOrder
    }

    fun addWish(): Boolean {
        val title = draftTitle.value.trim()
        if (title.length < 2) return false
        val newId = nextId("w")
        val updated = PureLogic.addWishReducer(
            list = wishesList.value,
            id = newId,
            title = title,
            detail = draftDetail.value,
            kind = draftKind.value
        )
        wishesList.value = updated
        val created = updated.first()
        wishThanks.value = created
        draftTitle.value = ""
        draftDetail.value = ""
        draftNamed.value = false
        return true
    }

    fun completeDay(day: Int): Int {
        val next = PureLogic.completeDayReducer(completedTaskDays.value, day, FakeData.taskPack.totalDays)
        completedTaskDays.value = next
        return next
    }

    fun addBabyLog(
        childId: String,
        kind: String,
        summary: String,
        timeLabel: String? = null,
        byLabel: String? = null,
        dayOffset: Int = 0
    ) {
        val t = timeLabel ?: run {
            val c = Calendar.getInstance()
            String.format("%02d:%02d", c.get(Calendar.HOUR_OF_DAY), c.get(Calendar.MINUTE))
        }
        val by = byLabel ?: if (roleId.value == "helper") "姐姐 Siti" else "媽媽 Agnes"
        babyLogs.value = PureLogic.appendBabyLogReducer(
            babyLogs.value, nextId("bl"), childId, kind, dayOffset, t, summary, by
        )
        lastLoggedChildId.value = childId
    }

    fun redeemStarProduct(productId: String): RedeemResult {
        val p = FakeData.starProducts.firstOrNull { it.id == productId } ?: return RedeemResult.UNAVAILABLE
        if (p.stockStatus != "available") return RedeemResult.UNAVAILABLE
        if (starBalance.value < p.costStars) return RedeemResult.INSUFFICIENT
        starBalance.value -= p.costStars
        starLedger.value = listOf(StarledgerItem("兌換${p.title}", -p.costStars, "2027/01/01")) + starLedger.value
        return RedeemResult.SUCCESS
    }

    fun checkInStars(): Boolean {
        if (starCheckedIn.value) return false
        starCheckedIn.value = true
        starBalance.value += 10
        starLedger.value = listOf(StarledgerItem("每日簽到獎勵", 10, "2027/01/01")) + starLedger.value
        return true
    }

    fun confirmRewardTask(taskId: String) {
        val task = rewardTasks.value.firstOrNull { it.id == taskId } ?: return
        if (task.done) return
        rewardTasks.value = rewardTasks.value.map { if (it.id == taskId) it.copy(done = true) else it }
        rewardBalances.value = rewardBalances.value.toMutableMap().apply {
            put(task.childId, (this[task.childId] ?: 0) + task.stars)
        }
    }

    fun addRewardTask(childId: String, title: String, stars: Int): Boolean {
        if (title.trim().isEmpty() || stars <= 0) return false
        rewardTasks.value = rewardTasks.value + RewardtasksItem(nextId("rt"), childId, title.trim(), stars, false)
        return true
    }

    fun redeemGift(childId: String, giftId: String): Boolean {
        val gift = rewardGifts.value.firstOrNull { it.id == giftId } ?: return false
        val cur = rewardBalances.value[childId] ?: 0
        if (cur < gift.costStars) return false
        rewardBalances.value = rewardBalances.value.toMutableMap().apply { put(childId, cur - gift.costStars) }
        return true
    }

    fun addBankEntry(childId: String, kind: String, amountHkd: Int, note: String, confirmed: Boolean): Boolean {
        if (!confirmed || amountHkd <= 0) return false
        bankEntries.value = listOf(
            BankentriesItem(nextId("bk"), childId, kind, amountHkd, note.ifBlank { "零用錢記錄" }, "2027/01/01", true)
        ) + bankEntries.value
        return true
    }

    fun bankBalance(childId: String): Int =
        bankEntries.value.filter { it.childId == childId }.sumOf { if (it.kind == "in") it.amountHkd else -it.amountHkd }

    fun createFakeOrder(title: String, qty: Int, amountHkd: Int, venue: String): String {
        val id = nextId("ord")
        val code = ((amountHkd * 31 + qty * 17) % 9000 + 1000).toString()
        val item = OrdersItem(id, title, amountHkd, "unused", "2027/01/16 10:00", venue, qty, code)
        orders.value = listOf(item) + orders.value
        lastCreatedOrderId.value = id
        return id
    }

    fun setOrderVoucher(orderId: String, state: String) {
        orders.value = orders.value.map { if (it.id == orderId) it.copy(voucherState = state) else it }
    }

    fun claimCertificate(id: String) {
        certificates.value = certificates.value.map { if (it.id == id) it.copy(claimState = "claimed") else it }
    }

    fun addChild(name: String, dobLabel: String, gender: String, stageLabel: String): ChildrenItem {
        val item = ChildrenItem(nextId("c"), name.trim(), "新生成員", gender, dobLabel, stageLabel, true, "coral")
        childrenList.value = childrenList.value + item
        return item
    }

    fun addCalendarEvent(day: Int, title: String, timeLabel: String, location: String) {
        calendarEvents.value = calendarEvents.value + CalendareventsItem(
            nextId("ev"), day.coerceIn(1, 31), title.ifBlank { "家庭日程" }, timeLabel.ifBlank { "10:00" }, "custom", location.ifBlank { "屋企" }
        )
    }

    fun resetAll() {
        backStack.value = listOf("/proto/home")
        roleId.value = "parent"
        lang.value = Lang.zhHK
        userTier.value = "free"
        selectedAdvisorId.value = FakeData.advisors.first().id
        aiConsentGiven.value = false
        loggedIn.value = true
        toast.value = null
        childrenList.value = FakeData.children.toList()
        profileName.value = FakeData.user.name
        familyCompletion.value = 60
        wishesList.value = FakeData.wishes.toList()
        votedIds.value = emptySet()
        frozenOrder.value = emptyList()
        draftTitle.value = ""
        draftDetail.value = ""
        draftKind.value = "new_feature"
        draftNamed.value = false
        wishThanks.value = null
        completedTaskDays.value = 0
        taskReactions.value = emptyMap()
        reluctantOpen.value = emptySet()
        babyLogs.value = FakeData.babyLogs.toList()
        lastLoggedChildId.value = "c3"
        orders.value = FakeData.orders.toList()
        voucherPreview.value = emptyMap()
        lastCreatedOrderId.value = ""
        certificates.value = FakeData.certificates.toList()
        starBalance.value = FakeData.starWallet.balance
        starBalanceNullDemo.value = false
        starCheckedIn.value = false
        starLedger.value = FakeData.starLedger.toList()
        rewardBalances.value = FakeData.rewardBalances.associate { it.childId to it.stars }
        rewardTasks.value = FakeData.rewardTasks.toList()
        rewardGifts.value = FakeData.rewardGifts.toList()
        bankEntries.value = FakeData.bankEntries.toList()
        calendarEvents.value = FakeData.calendarEvents.toList()
        sisJoined.value = false
        notifPrefs.value = mapOf("活動提醒" to true, "每週摘要" to true, "安靜時段" to false)
        privacyToggles.value = mapOf("個人化課程推薦" to true, "匿名使用數據改善服務" to false)
        deletePending.value = false
        lastExport.value = null
        favoriteIds.value = listOf("cs1", "cs3", "ac1")
        documents.value = FakeData.documents.toList()
        parentingBabyStage.value = false
        vomitLogs.value = seedVomitLogs()
        kicksToday.value = 3
        pregMoodLogged.value = false
        chatMessages.value = listOf(ChatMsg("m-init", fromUser = false, text = "Hello Agnes！今日想傾啲咩？我可以陪你睇課程、活動或者日常教養問題。"))
        likedIds.value = emptySet()
        dislikedIds.value = emptySet()
        helperDoneIds.value = emptySet()
        driverDoneIds.value = emptySet()
        driverArrivedIds.value = emptySet()
        handoffReplies.value = emptyMap()
        showToast("已重置全部示範資料")
    }

    private fun seedVomitLogs(): List<VomitEntry> = listOf(
        VomitEntry("v-t1", 0, "14:20", "中等"),
        VomitEntry("v-t2", 0, "08:30", "輕微"),
        VomitEntry("v-1a", 1, "07:50", "嚴重"),
        VomitEntry("v-2a", 2, "09:10", "中等"),
        VomitEntry("v-2b", 2, "13:40", "輕微"),
        VomitEntry("v-3a", 3, "08:15", "中等"),
        VomitEntry("v-4a", 4, "10:00", "中等"),
        VomitEntry("v-5a", 5, "07:30", "輕微"),
        VomitEntry("v-5b", 5, "18:20", "嚴重"),
        VomitEntry("v-6a", 6, "08:45", "中等")
    )
}
