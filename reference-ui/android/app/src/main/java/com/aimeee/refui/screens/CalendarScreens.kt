package com.aimeee.refui.screens

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.state.ChatSheetLine
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*
import java.util.Calendar

private val dowShort = listOf("一", "二", "三", "四", "五", "六", "日")
private val dowFull = listOf("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日")

@Composable
fun CalendarScreen() {
    val store = LocalStore.current
    var selectedDay by remember { mutableStateOf(1) }
    var monthOffset by remember { mutableStateOf(0) }
    var listMode by remember { mutableStateOf(false) }
    var sheet by remember { mutableStateOf<String?>(null) }
    var detailEventId by remember { mutableStateOf<String?>(null) }
    var evTitle by remember { mutableStateOf("") }
    var evTime by remember { mutableStateOf("10:00–11:00") }
    var evPlace by remember { mutableStateOf("") }
    var evDay by remember { mutableStateOf(1) }

    val firstCal = Calendar.getInstance().apply { set(2027, Calendar.JANUARY, 1, 0, 0, 0) }
    val janOffset = (firstCal.get(Calendar.DAY_OF_WEEK) + 5) % 7 // Jan 1 2027 Friday -> 4
    val monthLabels = listOf("2026年12月", "2027年1月", "2027年2月")

    fun dowLabel(day: Int): String {
        val c = Calendar.getInstance().apply { set(2027, Calendar.JANUARY, day) }
        val idx = (c.get(Calendar.DAY_OF_WEEK) + 5) % 7
        return dowFull[idx]
    }

    val selectedEvents = store.calendarEvents.value.filter { it.day == selectedDay }.sortedBy { it.timeLabel }

    AimeeeScaffold(
        title = "全部日曆",
        onBack = { store.popRoute() },
        trailing = {
            Txt("姐姐日程 ›", RefType.s13, RefColors.orangeInk, FontWeight.Medium, modifier = Modifier.clickable { store.pushRoute("/proto/calendar/helper") }.padding(8.dp))
        },
        overlay = {
            if (sheet == "add") {
                SheetOverlay({ sheet = null }) {
                    Txt("新增日程", RefType.s20, RefColors.ink, FontWeight.Bold)
                    RefTextField(evTitle, { evTitle = it }, "日程標題（例：親子游泳班）")
                    RefTextField(evTime, { evTime = it }, "時間（例：10:00–11:00）")
                    RefTextField(evPlace, { evPlace = it }, "地點（例：灣仔游泳池）")
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Txt("日期：1月${evDay}日", RefType.s14, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                        SecondaryButton("−", { if (evDay > 1) evDay-- }, height = 36.dp)
                        Spacer(Modifier.width(8.dp))
                        SecondaryButton("＋", { if (evDay < 31) evDay++ }, height = 36.dp)
                    }
                    AaPrimaryButton("儲存", {
                        store.addCalendarEvent(evDay, evTitle, evTime, evPlace)
                        selectedDay = evDay
                        evTitle = ""
                        evPlace = ""
                        sheet = null
                        store.showToast("已加入日程")
                    })
                    SecondaryButton("關閉", { sheet = null }, Modifier.fillMaxWidth())
                }
            }
            detailEventId?.let { eid ->
                val ev = store.calendarEvents.value.firstOrNull { it.id == eid }
                if (ev != null) {
                    SheetOverlay({ detailEventId = null }) {
                        StatusBadge(if (ev.kind == "system") "系統日程" else "自訂日程")
                        Txt(ev.title, RefType.s22, RefColors.ink, FontWeight.Bold)
                        Txt("1月${ev.day}日（${dowLabel(ev.day)}）・${ev.timeLabel}", RefType.s14, RefColors.ink)
                        Txt("地點：${ev.location}", RefType.s14, RefColors.textSecondary)
                        AaPrimaryButton("查看詳情", { detailEventId = null; store.showToast("日程詳情已顯示（示範）") })
                        SecondaryButton("關閉", { detailEventId = null }, Modifier.fillMaxWidth())
                    }
                } else detailEventId = null
            }
            if (sheet == "month") {
                SheetOverlay({ sheet = null }) {
                    Txt("選擇月份", RefType.s20, RefColors.ink, FontWeight.Bold)
                    monthLabels.forEachIndexed { idx, m ->
                        PillChip(m, idx - 1 == monthOffset, { monthOffset = idx - 1; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(Modifier.size(36.dp).clip(CircleShape).clickable { monthOffset = (monthOffset - 1).coerceAtLeast(-1) }, contentAlignment = Alignment.Center) {
                        Txt("‹", RefType.s22, RefColors.ink)
                    }
                    Txt(monthLabels[(monthOffset + 1).coerceIn(0, 2)], RefType.s20, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f), align = androidx.compose.ui.text.style.TextAlign.Center)
                    Box(Modifier.size(36.dp).clip(CircleShape).clickable { monthOffset = (monthOffset + 1).coerceAtMost(1) }, contentAlignment = Alignment.Center) {
                        Txt("›", RefType.s22, RefColors.ink)
                    }
                }
                if (monthOffset != 0) {
                    Txt("預覽標題：${monthLabels[monthOffset + 1]}（日曆格顯示 1月 示範日子，點擊標題可重設）", RefType.s12, RefColors.textSecondary)
                }
                Row(modifier = Modifier.fillMaxWidth().clickable { sheet = "month" }) {
                    dowShort.forEach { d -> Txt(d, RefType.s12, RefColors.textSecondary, modifier = Modifier.weight(1f), align = androidx.compose.ui.text.style.TextAlign.Center) }
                }
                val cells = MutableList<Int?>(janOffset) { null } + (1..31).map { it as Int? }
                val padded = cells + List((7 - cells.size % 7) % 7) { null }
                padded.chunked(7).forEach { rowDays ->
                    Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        rowDays.forEach { d ->
                            Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.weight(1f).padding(vertical = 4.dp)) {
                                Box(
                                    modifier = Modifier.size(32.dp).clip(CircleShape)
                                        .background(if (d == selectedDay) RefColors.ctaStart else RefColors.surfaceCard)
                                        .then(if (d != null) Modifier.clickable { selectedDay = d } else Modifier),
                                    contentAlignment = Alignment.Center
                                ) {
                                    if (d != null) Txt("$d", RefType.s14, if (d == selectedDay) RefColors.surfaceCard else RefColors.ink, FontWeight.Medium)
                                }
                                val hasEv = d != null && store.calendarEvents.value.any { it.day == d }
                                if (hasEv) Box(Modifier.size(5.dp).clip(CircleShape).background(if (d == selectedDay) RefColors.ctaStart else RefColors.brandOrange)) else Spacer(Modifier.height(5.dp))
                            }
                        }
                    }
                }
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Txt("1月${selectedDay}日（${dowLabel(selectedDay)}）", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt("${selectedEvents.size} 項日程", RefType.s12, RefColors.textSecondary)
                }
                PillChip("全部日曆", !listMode, { listMode = false }, height = 30.dp)
                Spacer(Modifier.width(6.dp))
                PillChip("日程列表", listMode, { listMode = true }, height = 30.dp)
            }
            if (selectedEvents.isEmpty()) {
                EmptyStateCard("呢日暫時未有日程", "撳下面「新增日程」加一項家庭活動啦。")
            } else {
                selectedEvents.forEach { ev ->
                    SectionCard(onClick = { detailEventId = ev.id }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Box(Modifier.size(6.dp, 40.dp).clip(RefShapes.r8).background(if (ev.kind == "system") RefColors.eventBarGreen else RefColors.eventBarOrange))
                            Spacer(Modifier.width(12.dp))
                            Column(Modifier.weight(1f)) {
                                Txt(ev.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("${ev.timeLabel}・${ev.location}", RefType.s12, RefColors.textSecondary)
                            }
                            Txt("›", RefType.s18, RefColors.textSecondary)
                        }
                    }
                }
            }
            AaPrimaryButton("＋ 新增日程", { evDay = selectedDay; sheet = "add" })
            Spacer(Modifier.height(16.dp))
        }
    }
}

@Composable
fun HelperCalendarScreen(tabParam: String?) {
    val store = LocalStore.current
    fun parseTab(t: String?): Int = when (t) {
        "leave", "放假", "1" -> 1
        "chores", "家務", "2" -> 2
        "child-records", "child", "小朋友紀錄", "3" -> 3
        else -> 0
    }
    var tab by remember(tabParam) { mutableStateOf(parseTab(tabParam)) }
    var weekOffset by remember { mutableStateOf(0) }
    var selectedDayIdx by remember { mutableStateOf(5) }

    var leaveChatOpen by remember { mutableStateOf(false) }
    var leaveInput by remember { mutableStateOf("") }
    var manageSheet by remember { mutableStateOf<String?>(null) }
    var manageNote by remember { mutableStateOf("") }

    var childId by remember { mutableStateOf(store.lastLoggedChildId.value) }
    var dayOffset by remember { mutableStateOf(0) }

    AimeeeScaffold(
        title = "姐姐日程",
        onBack = { store.popRoute() },
        trailing = {
            Box(
                modifier = Modifier.clip(RefShapes.pill).background(RefColors.peachActionBg)
                    .clickable { store.setRole("helper") }.padding(horizontal = 10.dp, vertical = 6.dp)
            ) { Txt("切換去姐姐視角", RefType.s11, RefColors.peachActionText, FontWeight.Bold, maxLines = 1) }
        },
        overlay = {
            if (leaveChatOpen) {
                SheetOverlay({ leaveChatOpen = false }) {
                    Txt("同 ${FakeData.helper.name} 傾放假安排", RefType.s20, RefColors.ink, FontWeight.Bold)
                    store.leaveMessages.value.forEach { line ->
                        Box(
                            modifier = Modifier.fillMaxWidth().clip(RefShapes.r12)
                                .background(if (line.fromUser) RefColors.chipSelectedBg else RefColors.peachSoft).padding(10.dp)
                        ) { Txt(line.text, RefType.s13, RefColors.ink) }
                    }
                    RefTextField(leaveInput, { leaveInput = it }, "輸入訊息…")
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        AaPrimaryButton("發送", {
                            if (leaveInput.trim().isNotEmpty()) {
                                store.leaveMessages.value = store.leaveMessages.value + ChatSheetLine(true, "你：${leaveInput.trim()}")
                                leaveInput = ""
                            }
                        }, Modifier.weight(1f))
                        SecondaryButton("關閉", { leaveChatOpen = false })
                    }
                }
            }
            manageSheet?.let { mKind ->
                SheetOverlay({ manageSheet = null }) {
                    Txt(if (mKind == "rest") "調動休息日" else "記錄法定假日", RefType.s20, RefColors.ink, FontWeight.Bold)
                    val opts = if (mKind == "rest") listOf("逢星期日", "逢星期一", "逢星期三") else listOf("農曆年初一", "復活節假期", "國慶日", "聖誕節")
                    opts.forEach { o ->
                        PillChip(o, manageNote == o, { manageNote = o }, Modifier.fillMaxWidth(), 40.dp)
                    }
                    AaPrimaryButton("儲存", {
                        store.showToast("已儲存「$manageNote」（本地示範）")
                        manageSheet = null
                    }, enabled = manageNote.isNotBlank())
                }
            }
        }
    ) { mod ->
        Column(mod.fillMaxSize().padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Spacer(Modifier.height(2.dp))
            SegmentedPills(listOf("日程", "放假", "家務", "小朋友紀錄"), tab, { tab = it })
            Column(modifier = Modifier.weight(1f).fillMaxWidth().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                when (tab) {
                    0 -> {
                        SectionCard {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Box(Modifier.size(32.dp).clip(CircleShape).clickable { weekOffset = (weekOffset - 1).coerceAtLeast(-3) }, contentAlignment = Alignment.Center) { Txt("‹", RefType.s20) }
                                val range = when (weekOffset) {
                                    -1 -> "12月21日–12月27日"
                                    0 -> "12月28日–1月3日"
                                    1 -> "1月4日–1月10日"
                                    else -> if (weekOffset < 0) "12月${28 + weekOffset * 7}日–1月初" else "1月${4 + (weekOffset - 1) * 7}日–1月中"
                                }
                                Txt(range, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f), align = androidx.compose.ui.text.style.TextAlign.Center)
                                Box(Modifier.size(32.dp).clip(CircleShape).clickable { weekOffset = (weekOffset + 1).coerceAtMost(3) }, contentAlignment = Alignment.Center) { Txt("›", RefType.s20) }
                            }
                            Spacer(Modifier.height(8.dp))
                            Row(modifier = Modifier.fillMaxWidth()) {
                                val numbers = when (weekOffset) {
                                    -1 -> listOf(21, 22, 23, 24, 25, 26, 27)
                                    0 -> listOf(28, 29, 30, 31, 1, 2, 3)
                                    1 -> listOf(4, 5, 6, 7, 8, 9, 10)
                                    else -> List(7) { ((28 + weekOffset * 7 + it - 1) % 31) + 1 }
                                }
                                for (i in 0..6) {
                                    Column(
                                        modifier = Modifier.weight(1f).clip(RefShapes.r12).clickable { selectedDayIdx = i }.padding(vertical = 6.dp),
                                        horizontalAlignment = Alignment.CenterHorizontally
                                    ) {
                                        Txt(dowShort[i], RefType.s12, RefColors.textSecondary)
                                        Box(Modifier.size(34.dp).clip(CircleShape).background(if (selectedDayIdx == i) RefColors.dateBlobPeach else RefColors.surfaceCard), contentAlignment = Alignment.Center) {
                                            Txt("${numbers[i]}", RefType.s14, if (selectedDayIdx == i) RefColors.orangeInk else RefColors.ink, FontWeight.Bold)
                                        }
                                    }
                                }
                            }
                            if (store.sisJoined.value) {
                                Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.joinedBg).padding(10.dp), contentAlignment = Alignment.Center) {
                                    Txt("✓ 已加入姐姐日程", RefType.s13, RefColors.joinedInk, FontWeight.Bold)
                                }
                            } else {
                                SecondaryButton("加入姐姐日程", { store.sisJoined.value = true; store.showToast("已加入姐姐日程，轉星期都會保持") }, Modifier.fillMaxWidth(), height = 40.dp)
                            }
                        }

                        val dayNum = when (weekOffset) {
                            0 -> listOf(28, 29, 30, 31, 1, 2, 3)[selectedDayIdx]
                            -1 -> 21 + selectedDayIdx
                            1 -> 4 + selectedDayIdx
                            else -> 1 + selectedDayIdx
                        }
                        val monthNum = if (weekOffset == 0 && dayNum >= 28) 12 else if (weekOffset == -1) 12 else 1
                        val sisList = FakeData.sisEvents.filter { it.weekOffset == weekOffset && it.weekday == selectedDayIdx }
                        Txt("${monthNum}月${dayNum}日（${dowFull[selectedDayIdx]}）・${sisList.size} 項安排", RefType.s16, RefColors.ink, FontWeight.Bold)
                        if (sisList.isEmpty()) {
                            EmptyStateCard("當日未有安排", "呢一日姐姐嘅時間比較彈性。")
                        } else {
                            sisList.forEach { ev ->
                                SectionCard {
                                    Row(verticalAlignment = Alignment.CenterVertically) {
                                        Box(Modifier.size(4.dp, 48.dp).clip(RefShapes.r8).background(if (ev.tone == "green") RefColors.eventBarGreen else RefColors.eventBarOrange))
                                        Spacer(Modifier.width(10.dp))
                                        Column(Modifier.width(50.dp)) {
                                            Txt(ev.start, RefType.s13, RefColors.ink, FontWeight.Bold)
                                            Txt(ev.end, RefType.s11, RefColors.textSecondary)
                                        }
                                        Spacer(Modifier.width(10.dp))
                                        Column(Modifier.weight(1f)) {
                                            Txt(ev.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                            Txt(ev.subtitle, RefType.s12, RefColors.textSecondary)
                                        }
                                    }
                                }
                            }
                        }
                        SecondaryButton("開啟日曆（全部行事曆）›", { store.pushRoute("/proto/calendar") }, Modifier.fillMaxWidth())
                    }

                    1 -> {
                        Txt("休息日與假期", RefType.s18, RefColors.ink, FontWeight.Bold)
                        SectionCard {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                AvatarDisc(FakeData.helper.initial, RefColors.chipSelectedBg, 44.dp)
                                Spacer(Modifier.width(12.dp))
                                Column(Modifier.weight(1f)) {
                                    Txt(FakeData.helper.name, RefType.s16, RefColors.ink, FontWeight.Bold)
                                    Txt("固定休息日", RefType.s12, RefColors.textSecondary)
                                }
                                Box(Modifier.clip(RefShapes.pill).background(RefColors.peachSoft).padding(horizontal = 12.dp, vertical = 6.dp)) {
                                    Txt(FakeData.helper.restDayLabel, RefType.s12, RefColors.ink)
                                }
                            }
                        }
                        SectionCard {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Txt("放假申請", RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                                StatusBadge("✓已同意", RefColors.successSoft, RefColors.successInk)
                            }
                            Row(
                                modifier = Modifier.fillMaxWidth().clip(RefShapes.r16).background(RefColors.peachSoft).padding(12.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Column(Modifier.weight(1f)) {
                                    Txt("開始・${FakeData.helper.startWeekdayLabel}", RefType.s12, RefColors.textSecondary)
                                    Txt(FakeData.helper.startDateLabel, RefType.s16, RefColors.ink, FontWeight.Bold)
                                }
                                Txt("→", RefType.s18, RefColors.orangeInk)
                                Column(Modifier.weight(1f), horizontalAlignment = Alignment.End) {
                                    Txt("結束・${FakeData.helper.endWeekdayLabel}", RefType.s12, RefColors.textSecondary)
                                    Txt(FakeData.helper.endDateLabel, RefType.s16, RefColors.ink, FontWeight.Bold)
                                }
                            }
                            Txt("原因：${FakeData.helper.reason}", RefType.s13, RefColors.textSecondary)
                            SecondaryButton("對話", { leaveChatOpen = true }, Modifier.fillMaxWidth())
                        }
                        Txt("管理假期", RefType.s18, RefColors.ink, FontWeight.Bold)
                        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                            SectionCard(modifier = Modifier.weight(1f), onClick = { manageSheet = "rest"; manageNote = FakeData.helper.restDayLabel }) {
                                Txt("調動休息日", RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("更改每週固定放假日子", RefType.s12, RefColors.textSecondary)
                            }
                            SectionCard(modifier = Modifier.weight(1f), onClick = { manageSheet = "stat" }) {
                                Txt("記錄法定假日", RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("新增公眾假期安排", RefType.s12, RefColors.textSecondary)
                            }
                        }
                    }

                    2 -> {
                        SectionCard {
                            Txt("此分頁 Figma 未有畫面，以簡潔示範清單補足導航", RefType.s12, RefColors.textSecondary)
                        }
                        store.chores.value.forEach { c ->
                            SectionCard(onClick = {
                                store.chores.value = store.chores.value.map { if (it.id == c.id) it.copy(done = !it.done) else it }
                            }) {
                                Row(verticalAlignment = Alignment.CenterVertically) {
                                    Txt(if (c.done) "☑" else "□", RefType.s20, if (c.done) RefColors.successInk else RefColors.textSecondary)
                                    Spacer(Modifier.width(12.dp))
                                    Txt(c.title, RefType.s16, if (c.done) RefColors.textSecondary else RefColors.ink, FontWeight.Medium)
                                }
                            }
                        }
                    }

                    3 -> {
                        Column {
                            Txt("小朋友紀錄", RefType.s20, RefColors.ink, FontWeight.Bold)
                            Txt("睇返飲食、瞓覺同用藥紀錄。", RefType.s13, RefColors.textSecondary)
                        }
                        Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            store.childrenList.value.take(3).forEach { c ->
                                val sel = c.id == childId
                                Row(
                                    modifier = Modifier.height(40.dp).clip(RefShapes.pill)
                                        .background(if (sel) RefColors.peachActionBg else RefColors.surfaceCard)
                                        .border(1.dp, if (sel) RefColors.sisChipBorder else RefColors.chipPlainBorder, RefShapes.pill)
                                        .clickable { childId = c.id }.padding(horizontal = 10.dp),
                                    verticalAlignment = Alignment.CenterVertically
                                ) {
                                    AvatarDisc(c.name, RefColors.surfaceCard, 24.dp)
                                    Spacer(Modifier.width(6.dp))
                                    Txt(c.name, RefType.s13, RefColors.ink, FontWeight.Medium)
                                }
                            }
                        }
                        val dateLabel = when (dayOffset) {
                            0 -> "今日・1月1日"
                            -1 -> "昨日・12月31日"
                            -2 -> "前日・12月30日"
                            else -> "前${-dayOffset}日"
                        }
                        SectionCard(padding = 12.dp) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Box(Modifier.size(36.dp).clip(CircleShape).clickable { dayOffset = (dayOffset - 1).coerceAtLeast(-6) }, contentAlignment = Alignment.Center) { Txt("‹", RefType.s20) }
                                Txt(dateLabel, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f), align = androidx.compose.ui.text.style.TextAlign.Center)
                                Box(Modifier.size(36.dp).clip(CircleShape).clickable { dayOffset = (dayOffset + 1).coerceAtMost(0) }, contentAlignment = Alignment.Center) { Txt("›", RefType.s20) }
                            }
                        }

                        val selectedChild = store.childrenList.value.firstOrNull { it.id == childId } ?: store.childrenList.value.first()
                        val logs = store.babyLogs.value.filter { it.childId == childId && it.dayOffset == dayOffset }
                        if (logs.isEmpty()) {
                            SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 24.dp) {
                                Image(painterResource(drawableRes("eee_fab")), null, Modifier.size(72.dp))
                                Txt(if (dayOffset == 0) "${selectedChild.name} 今日未有紀錄" else "${selectedChild.name} 當日未有紀錄", RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("姐姐用手機嘅「Log」記低之後，\n呢度就會見到。", RefType.s13, RefColors.textSecondary)
                            }
                        } else {
                            logs.asReversed().forEach { log ->
                                SectionCard {
                                    Row(verticalAlignment = Alignment.CenterVertically) {
                                        StatusBadge(babyKindLabel(log.kind), RefColors.chipSelectedBg, RefColors.chipSelectedText)
                                        Spacer(Modifier.width(10.dp))
                                        Column(Modifier.weight(1f)) {
                                            Txt(log.summary, RefType.s14, RefColors.ink, FontWeight.Bold)
                                            Txt("記錄者：${log.byLabel}", RefType.s12, RefColors.textSecondary)
                                        }
                                        Txt(log.timeLabel, RefType.s14, RefColors.orangeInk, FontWeight.Bold)
                                    }
                                }
                            }
                        }
                        SecondaryButton("模擬姐姐記一筆", {
                            store.addBabyLog(childId, "bottle", "樽餵 110 mL", timeLabel = "剛剛", byLabel = "姐姐 Siti", dayOffset = dayOffset)
                            store.showToast("已模擬姐姐新增一筆紀錄")
                        }, Modifier.fillMaxWidth())
                    }
                }
                Spacer(Modifier.height(16.dp))
            }
        }
    }
}

fun babyKindLabel(kind: String): String = when (kind) {
    "bottle" -> "樽餵"
    "breastfeed" -> "埋身"
    "pump" -> "泵奶"
    "sleep" -> "睡眠"
    "nappy" -> "尿片"
    "solids" -> "副食"
    "temp" -> "體溫"
    "medicine" -> "藥物"
    "growth" -> "生長"
    else -> kind
}
