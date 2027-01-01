package com.aimeee.refui.screens

import androidx.compose.foundation.background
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
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.state.MemoryItem
import com.aimeee.refui.state.SimpleItem
import com.aimeee.refui.state.VomitEntry
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

private val pregnancyLinks = listOf(
    Triple("孕吐記錄", "/proto/parenting/vomit", "記"),
    Triple("孕期日曆", "/proto/parenting/pregcal", "曆"),
    Triple("待產包清單", "/proto/parenting/prep", "包"),
    Triple("孕期里程碑", "/proto/parenting/milestones", "碑"),
    Triple("胎動記錄", "/proto/parenting/kicks", "動"),
    Triple("孕期待辦", "/proto/parenting/todo", "辦"),
    Triple("產檢提示", "/proto/parenting/notices", "檢"),
    Triple("媽媽日誌", "/proto/parenting/mum-log", "誌")
)

@Composable
fun ParentingHubScreen() {
    val store = LocalStore.current
    val babyStage = store.parentingBabyStage.value
    AimeeeScaffold(title = "育兒", onBack = { store.popRoute() }, showHubButton = true) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SegmentedPills(listOf("懷孕中", "BB 出世後"), if (babyStage) 1 else 0, { store.parentingBabyStage.value = it == 1 })
            if (!babyStage) {
                SectionCard(bg = RefColors.peachSoft, borderColor = RefColors.hairline, onClick = { store.pushRoute("/proto/parenting/pregnancy") }) {
                    Txt("孕中期・16週3天", RefType.s22, RefColors.ink, FontWeight.Bold)
                    Txt("BB 大約有牛油果咁大・預產期 2027/03/05", RefType.s13, RefColors.textSecondary)
                    Txt("進入孕期日誌 ›", RefType.s13, RefColors.orangeInk, FontWeight.Bold)
                }
                PregnancyQuickGrid()
            } else {
                Txt("BB 日常快速記錄", RefType.s18, RefColors.ink, FontWeight.Bold)
                listOf(listOf("餵奶", "睡眠"), listOf("尿片", "生長")).forEach { row ->
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        row.forEach { label ->
                            SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/parenting/baby-log") }) {
                                Txt(label, RefType.s18, RefColors.ink, FontWeight.Bold)
                                Txt("去記一筆 ›", RefType.s12, RefColors.orangeInk)
                            }
                        }
                    }
                }
                SectionCard(onClick = { store.pushRoute("/proto/parenting/timeline") }) {
                    Txt("成長旅程・時間線", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt("記低每個珍貴「第一次」 ›", RefType.s13, RefColors.orangeInk)
                }
                SectionCard(onClick = { store.pushRoute("/proto/parenting/vaccines") }) {
                    Txt("下次疫苗／覆診", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt("2 個月免疫接種・待安排 ›", RefType.s13, RefColors.textSecondary)
                }
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/parenting/mum-log") }) { Txt("媽媽日誌", RefType.s16, RefColors.ink, FontWeight.Bold) }
                    SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/parenting/food") }) { Txt("副食記錄", RefType.s16, RefColors.ink, FontWeight.Bold) }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
private fun PregnancyQuickGrid() {
    val store = LocalStore.current
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        pregnancyLinks.chunked(4).forEach { rowItems ->
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                rowItems.forEach { (title, route, glyph) ->
                    SectionCard(modifier = Modifier.weight(1f), padding = 10.dp, horizontalAlignment = Alignment.CenterHorizontally, onClick = { store.pushRoute(route) }) {
                        AvatarDisc(glyph, RefColors.chipSelectedBg, 36.dp)
                        Txt(title, RefType.s12, RefColors.ink, FontWeight.Medium, maxLines = 2)
                    }
                }
            }
        }
    }
}

@Composable
fun PregnancyHomeScreen() {
    val store = LocalStore.current
    var moodSheet by remember { mutableStateOf(false) }
    AimeeeScaffold(
        title = "孕期日誌",
        onBack = { store.popRoute() },
        overlay = {
            if (moodSheet) {
                SheetOverlay({ moodSheet = false }) {
                    Txt("記低今日心情", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("平和", "開心", "疲倦", "緊張").forEach { m ->
                        PillChip(m, store.pregMoodLabel.value == m, { store.pregMoodLabel.value = m }, Modifier.fillMaxWidth(), 40.dp)
                    }
                    AaPrimaryButton("儲存心情", { store.pregMoodLogged.value = true; moodSheet = false; store.showToast("已記錄今日心情") })
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard(bg = RefColors.surfaceCard, padding = 0.dp) {
                Box(Modifier.fillMaxWidth().background(peachBandBrush).padding(24.dp)) {
                    Column {
                        Txt("孕中期・第 16 週第 3 天", RefType.s14, RefColors.surfaceCard, FontWeight.Medium)
                        Txt("BB 大約有牛油果咁大", RefType.s28, RefColors.surfaceCard, FontWeight.Bold)
                        Txt("約 11 cm・體重約 100 g（示範數據）", RefType.s13, RefColors.surfaceCard)
                    }
                }
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Row {
                        Column(Modifier.weight(1f)) { Txt("預產期", RefType.s12, RefColors.textSecondary); Txt("2027/03/05", RefType.s16, RefColors.ink, FontWeight.Bold) }
                        Column(Modifier.weight(1f)) { Txt("倒數（示範）", RefType.s12, RefColors.textSecondary); Txt("距離預產期 63 天", RefType.s16, RefColors.orangeInk, FontWeight.Bold) }
                    }
                    PillChip(if (store.pregMoodLogged.value) "今日已記錄（${store.pregMoodLabel.value}）・修改" else "記低今日心情", store.pregMoodLogged.value, { moodSheet = true })
                }
            }
            SectionTitle("孕期小工具")
            PregnancyQuickGrid()
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun VomitScreen() {
    val store = LocalStore.current
    var sheet by remember { mutableStateOf<String?>(null) } // "add" | "edit" | "delete"
    var editingId by remember { mutableStateOf<String?>(null) }
    var timeText by remember { mutableStateOf("15:30") }
    var level by remember { mutableStateOf("中等") }
    var selectedDay by remember { mutableStateOf(0) }

    val logs = store.vomitLogs.value
    val todayCount = logs.count { it.dayIndex == 0 }
    val weekCount = logs.size
    val dayCounts = (0..6).map { d -> logs.count { it.dayIndex == d } }
    val maxCount = (dayCounts.maxOrNull() ?: 1).coerceAtLeast(1)
    val dayLabels = listOf("今日", "昨日", "12/30", "12/29", "12/28", "12/27", "12/26")

    AimeeeScaffold(
        title = "孕吐記錄",
        onBack = { store.popRoute() },
        trailing = {
            Box(Modifier.clip(RefShapes.pill).background(RefColors.peachActionBg).clickable { level = "中等"; timeText = "15:30"; sheet = "add" }.padding(horizontal = 12.dp, vertical = 8.dp)) {
                Txt("＋ 記錄一次", RefType.s13, RefColors.peachActionText, FontWeight.Bold)
            }
        },
        overlay = {
            when (sheet) {
                "add" -> SheetOverlay({ sheet = null }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Txt("記錄一次孕吐", RefType.s20, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                        Txt("關閉", RefType.s14, RefColors.orangeInk, modifier = Modifier.clickable { sheet = null }.padding(8.dp))
                    }
                    Txt("日期：${dayLabels.getOrElse(selectedDay) { "當日" }}（${if (selectedDay == 0) "今日・1月1日" else "過去7日內"}）", RefType.s13, RefColors.textSecondary)
                    Txt("時間", RefType.s14, RefColors.ink, FontWeight.Medium)
                    RefTextField(timeText, { timeText = it }, "例：14:20")
                    Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        listOf("07:30", "08:30", "12:30", "15:30", "18:30", "21:00").forEach { t -> PillChip(t, timeText == t, { timeText = t }, height = 30.dp) }
                    }
                    Txt("程度", RefType.s14, RefColors.ink, FontWeight.Medium)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf("輕微", "中等", "嚴重").forEach { l -> PillChip(l, level == l, { level = l }, Modifier.weight(1f)) }
                    }
                    AaPrimaryButton("儲存", {
                        val cleanTime = timeText.trim().ifBlank { "12:00" }
                        store.vomitLogs.value = listOf(VomitEntry(store.nextId("v"), selectedDay, cleanTime, level)) + store.vomitLogs.value
                        sheet = null
                        store.showToast("已儲存孕吐記錄")
                    })
                    Txt("記錄只儲存在本機（示範）。", RefType.s12, RefColors.textSecondary)
                }
                "edit" -> {
                    val entry = logs.firstOrNull { it.id == editingId }
                    if (entry != null) {
                        SheetOverlay({ sheet = null }) {
                            Txt("編輯孕吐記錄", RefType.s20, RefColors.ink, FontWeight.Bold)
                            Txt("日期：${dayLabels.getOrElse(entry.dayIndex) { "當日" }}", RefType.s13, RefColors.textSecondary)
                            RefTextField(timeText, { timeText = it }, "時間")
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                listOf("輕微", "中等", "嚴重").forEach { l -> PillChip(l, level == l, { level = l }, Modifier.weight(1f)) }
                            }
                            AaPrimaryButton("儲存", {
                                store.vomitLogs.value = store.vomitLogs.value.map { if (it.id == entry.id) it.copy(timeLabel = timeText.trim(), level = level) else it }
                                sheet = null
                                store.showToast("已更新記錄")
                            })
                            SecondaryButton("刪除記錄", { sheet = "delete" }, Modifier.fillMaxWidth())
                        }
                    } else sheet = null
                }
                "delete" -> {
                    CenterOverlay({ sheet = "edit" }) {
                        Txt("刪除這筆記錄？", RefType.s20, RefColors.ink, FontWeight.Bold)
                        Txt("刪除後不能還原", RefType.s14, RefColors.textSecondary)
                        AaPrimaryButton("刪除", {
                            store.vomitLogs.value = store.vomitLogs.value.filterNot { it.id == editingId }
                            sheet = null
                            store.showToast("已刪除記錄")
                        }, solidColor = RefColors.danger)
                        SecondaryButton("取消", { sheet = "edit" }, Modifier.fillMaxWidth())
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                SectionCard(modifier = Modifier.weight(1f), padding = 0.dp) {
                    Column(Modifier.fillMaxWidth().background(aaCtaBrush).padding(16.dp)) {
                        Txt("今日", RefType.s13, RefColors.surfaceCard)
                        Txt("${todayCount}次", RefType.s30, RefColors.surfaceCard, FontWeight.Bold)
                    }
                }
                SectionCard(modifier = Modifier.weight(1f)) {
                    Txt("最近7日", RefType.s13, RefColors.textSecondary)
                    Txt("${weekCount}次", RefType.s30, RefColors.orangeInk, FontWeight.Bold)
                }
            }
            SectionCard {
                Txt("過去7天", RefType.s16, RefColors.ink, FontWeight.Bold)
                Row(modifier = Modifier.fillMaxWidth().height(132.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    dayCounts.forEachIndexed { idx, count ->
                        Column(
                            modifier = Modifier.weight(1f).fillMaxHeight().clickable { selectedDay = idx },
                            verticalArrangement = Arrangement.Bottom,
                            horizontalAlignment = Alignment.CenterHorizontally
                        ) {
                            Txt("$count", RefType.s11, RefColors.textSecondary)
                            Spacer(Modifier.height(4.dp))
                            Box(
                                modifier = Modifier.fillMaxWidth().height(if (count == 0) 6.dp else (16 + count * 14).dp)
                                    .clip(RefShapes.r8)
                                    .background(if (selectedDay == idx) RefColors.ctaStart else RefColors.chipSelectedBorder)
                            )
                        }
                    }
                }
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    dayLabels.forEachIndexed { i, l ->
                        Txt(l, RefType.s11, if (selectedDay == i) RefColors.orangeInk else RefColors.textSecondary, modifier = Modifier.weight(1f), align = androidx.compose.ui.text.style.TextAlign.Center, maxLines = 1)
                    }
                }
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                Txt("${dayLabels.getOrElse(selectedDay) { "當日" }}嘅記錄", RefType.s18, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                SecondaryButton("＋ 記錄一次", { level = "中等"; timeText = "15:30"; sheet = "add" }, height = 36.dp)
            }
            val dayList = logs.filter { it.dayIndex == selectedDay }.sortedByDescending { it.timeLabel }
            if (dayList.isEmpty()) {
                EmptyStateCard("呢日冇孕吐記錄", "想記錄可以撳「＋ 記錄一次」。")
            } else {
                dayList.forEach { e ->
                    SectionCard(onClick = {
                        editingId = e.id; timeText = e.timeLabel; level = e.level; sheet = "edit"
                    }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Txt(e.timeLabel, RefType.s18, RefColors.ink, FontWeight.Bold, modifier = Modifier.width(72.dp))
                            StatusBadge(e.level, if (e.level == "嚴重") RefColors.warningBg else RefColors.chipSelectedBg, if (e.level == "嚴重") RefColors.warningText else RefColors.chipSelectedText)
                            Spacer(Modifier.weight(1f))
                            Txt("編輯 ›", RefType.s12, RefColors.textSecondary)
                        }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun BabyLogScreen(openParam: String? = null) {
    val store = LocalStore.current
    var childId by remember { mutableStateOf("c3") }
    var activeSheet by remember(openParam) { mutableStateOf(openParam) } // feed | sleep | nappy | growth
    var modeOption by remember { mutableStateOf(0) }
    var amount by remember { mutableStateOf(120) }

    fun openTrack(kind: String) {
        activeSheet = kind
        modeOption = 0
        amount = when (kind) { "feed" -> 120; "sleep" -> 60; "growth" -> 64; else -> 0 }
    }

    AimeeeScaffold(
        title = "寶寶日常記錄",
        onBack = { store.popRoute() },
        overlay = {
            activeSheet?.let { kind ->
                SheetOverlay({ activeSheet = null }) {
                    val title = when (kind) { "feed" -> "記錄餵奶"; "sleep" -> "記錄睡眠"; "nappy" -> "記錄尿片"; else -> "記錄生長體重" }
                    Txt(title, RefType.s20, RefColors.ink, FontWeight.Bold)
                    when (kind) {
                        "feed" -> {
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                PillChip("樽餵", modeOption == 0, { modeOption = 0 }, Modifier.weight(1f))
                                PillChip("埋身", modeOption == 1, { modeOption = 1 }, Modifier.weight(1f))
                            }
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Txt(if (modeOption == 0) "${amount} mL" else "${amount} 分鐘", RefType.s22, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.weight(1f))
                                SecondaryButton("−10", { amount = (amount - 10).coerceAtLeast(10) }, height = 38.dp)
                                Spacer(Modifier.width(8.dp))
                                SecondaryButton("＋10", { amount += 10 }, height = 38.dp)
                            }
                        }
                        "sleep" -> {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Txt("睡眠 $amount 分鐘", RefType.s22, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.weight(1f))
                                SecondaryButton("−15", { amount = (amount - 15).coerceAtLeast(15) }, height = 38.dp)
                                Spacer(Modifier.width(8.dp))
                                SecondaryButton("＋15", { amount += 15 }, height = 38.dp)
                            }
                        }
                        "nappy" -> {
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                PillChip("濕尿片", modeOption == 0, { modeOption = 0 }, Modifier.weight(1f))
                                PillChip("便便", modeOption == 1, { modeOption = 1 }, Modifier.weight(1f))
                            }
                        }
                        else -> {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Txt("體重 ${amount / 10}.${amount % 10} kg", RefType.s22, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.weight(1f))
                                SecondaryButton("−0.1", { amount = (amount - 1).coerceAtLeast(20) }, height = 38.dp)
                                Spacer(Modifier.width(8.dp))
                                SecondaryButton("＋0.1", { amount += 1 }, height = 38.dp)
                            }
                        }
                    }
                    AaPrimaryButton("儲存紀錄", {
                        val (k, summary) = when (kind) {
                            "feed" -> if (modeOption == 0) "bottle" to "樽餵 ${amount} mL" else "breastfeed" to "埋身餵奶 ${amount} 分鐘"
                            "sleep" -> "sleep" to "睡眠 $amount 分鐘"
                            "nappy" -> "nappy" to "尿片・${if (modeOption == 0) "濕尿片" else "便便"}"
                            else -> "growth" to "體重 ${amount / 10}.${amount % 10} kg"
                        }
                        store.addBabyLog(childId, k, summary)
                        activeSheet = null
                        store.showToast("已儲存到今日摘要")
                    })
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                store.childrenList.value.take(3).forEach { c -> PillChip(c.name, childId == c.id, { childId = c.id }, Modifier.weight(1f)) }
            }
            val tiles = listOf(Triple("餵奶", "feed", listOf("bottle", "breastfeed")), Triple("睡眠", "sleep", listOf("sleep")), Triple("尿片", "nappy", listOf("nappy")), Triple("生長", "growth", listOf("growth")))
            val allLogs = store.babyLogs.value.filter { it.childId == childId }
            tiles.chunked(2).forEach { pair ->
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    pair.forEach { (label, key, kinds) ->
                        val last = allLogs.lastOrNull { it.kind in kinds }
                        SectionCard(modifier = Modifier.weight(1f), onClick = { openTrack(key) }) {
                            Txt(label, RefType.s18, RefColors.ink, FontWeight.Bold)
                            Txt(if (last != null) "${last.timeLabel}・${last.summary}" else "今日未有紀錄", RefType.s12, RefColors.textSecondary, maxLines = 2)
                            Txt("＋ 記一筆", RefType.s12, RefColors.orangeInk, FontWeight.Medium)
                        }
                    }
                }
            }
            SectionTitle("今日摘要")
            val todayLogs = allLogs.filter { it.dayOffset == 0 }
            if (todayLogs.isEmpty()) EmptyStateCard("今日仲未有紀錄", "撳上面 4 個格仔幫 BB 記低第一筆。")
            todayLogs.forEach { l ->
                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        StatusBadge(babyKindLabel(l.kind), RefColors.chipSelectedBg, RefColors.chipSelectedText)
                        Spacer(Modifier.width(8.dp))
                        Column(Modifier.weight(1f)) {
                            Txt(l.summary, RefType.s14, RefColors.ink, FontWeight.Medium)
                            Txt("${l.timeLabel}・${l.byLabel}", RefType.s11, RefColors.textSecondary)
                        }
                        Txt("移除", RefType.s12, RefColors.danger, modifier = Modifier.clickable { store.babyLogs.value = store.babyLogs.value.filterNot { it.id == l.id } }.padding(4.dp))
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun TimelineScreen() {
    val store = LocalStore.current
    var memories by remember { mutableStateOf(listOf(MemoryItem("m1", "第一次笑", "2個月", "對住媽媽嘅笑容真係好甜。"), MemoryItem("m2", "平安出世", "出世當日", "第一次見到妳，好感動。"))) }
    var sheet by remember { mutableStateOf(false) }
    var title by remember { mutableStateOf("第一次翻身") }
    var note by remember { mutableStateOf("") }

    AimeeeScaffold(
        title = "成長時間線",
        onBack = { store.popRoute() },
        overlay = {
            if (sheet) {
                SheetOverlay({ sheet = false }) {
                    Txt("記低第一次", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf("第一次笑", "第一次翻身", "第一次叫媽媽").forEach { t -> PillChip(t, title == t, { title = t }, Modifier.weight(1f), height = 38.dp) }
                    }
                    RefTextField(note, { note = it }, "想記低嘅說話…")
                    AaPrimaryButton("加入時間線", {
                        memories = listOf(MemoryItem(store.nextId("mem"), title, "2027年1月1日", note.ifBlank { "值得紀念嘅一日" })) + memories
                        note = ""
                        sheet = false
                        store.showToast("已加入成長時間線")
                    })
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Txt("每個小朋友都有自己嘅步伐", RefType.s13, RefColors.textSecondary)
            AaPrimaryButton("＋ 記低第一次", { sheet = true })
            memories.forEach { m ->
                SectionCard {
                    StatusBadge(m.dateLabel, RefColors.lavenderSoft, RefColors.scriptPurple)
                    Txt(m.title, RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt(m.note, RefType.s14, RefColors.textSecondary)
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun VaccinesScreen() {
    val store = LocalStore.current
    val visits = listOf("出生" to "卡介苗・乙肝疫苗第一針", "1個月" to "乙肝疫苗第二針", "2個月" to "五合一疫苗第一劑", "4個月" to "五合一疫苗第二劑", "6個月" to "六合一疫苗第三劑", "12個月" to "麻疹流行性腮腺炎德國麻疹疫苗")
    AimeeeScaffold(title = "疫苗接種", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            visits.forEach { (age, name) ->
                val done = age in store.vaccinesDone.value
                val booked = age == "2個月"
                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Txt("$age・$name", RefType.s16, RefColors.ink, FontWeight.Bold)
                            StatusBadge(if (done) "已接種" else if (booked) "已預約" else "待安排", if (done) RefColors.successSoft else RefColors.chipSelectedBg, if (done) RefColors.successInk else RefColors.chipSelectedText)
                        }
                    }
                    SecondaryButton(if (done) "取消已接種標記" else "記低接種日期", {
                        store.vaccinesDone.value = if (done) store.vaccinesDone.value - age else store.vaccinesDone.value + age
                    }, height = 36.dp)
                }
            }
            Txt("資料來源參考：香港衛生署免疫接種計劃（示範文字）", RefType.s12, RefColors.textSecondary)
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun ParentingSimpleScreen(sub: String) {
    val store = LocalStore.current
    val titles = mapOf(
        "kicks" to "胎動記錄", "prep" to "待產包清單", "todo" to "孕期待辦", "notices" to "產檢提示",
        "milestones" to "孕期里程碑", "mum-log" to "媽媽日誌", "food" to "副食記錄", "pregcal" to "孕期日曆"
    )
    var input by remember { mutableStateOf("") }
    var mood by remember { mutableStateOf("平和") }
    var savedBanner by remember { mutableStateOf<String?>(null) }
    var extraItems by remember { mutableStateOf(listOf<SimpleItem>()) }

    AimeeeScaffold(title = titles[sub] ?: "孕期小工具", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            when (sub) {
                "kicks" -> {
                    SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 28.dp) {
                        Txt("今日已感覺", RefType.s14, RefColors.textSecondary)
                        Txt("${store.kicksToday.value} 次", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                        Spacer(Modifier.height(8.dp))
                        AaPrimaryButton("記一次胎動", { store.kicksToday.value += 1 })
                    }
                    SectionCard { Txt("胎動感覺因人而異，呢個計數器只作日常記錄參考，唔代替醫生建議。", RefType.s13, RefColors.textSecondary) }
                }
                "prep", "todo", "milestones" -> {
                    val (items, setter) = when (sub) {
                        "prep" -> store.prepItems.value to { v: List<SimpleItem> -> store.prepItems.value = v }
                        "todo" -> store.todoItems.value to { v: List<SimpleItem> -> store.todoItems.value = v }
                        else -> store.milestonesList.value to { v: List<SimpleItem> -> store.milestonesList.value = v }
                    }
                    (items + extraItems).forEach { it ->
                        SectionCard(onClick = {
                            val all = items + extraItems
                            val next = all.map { x -> if (x.id == it.id) x.copy(done = !x.done) else x }
                            setter(next.filter { x -> x.id in items.map { y -> y.id } })
                            extraItems = next.filter { x -> x.id !in items.map { y -> y.id } }
                        }) {
                            Row { Txt(if (it.done) "☑" else "□", RefType.s18, RefColors.orangeInk); Spacer(Modifier.width(10.dp)); Txt(it.title, RefType.s16, RefColors.ink) }
                        }
                    }
                    SectionCard {
                        RefTextField(input, { input = it }, "新增項目名稱")
                        SecondaryButton("＋ 加入清單", {
                            if (input.trim().isNotEmpty()) {
                                extraItems = extraItems + SimpleItem(store.nextId("si"), input.trim())
                                input = ""
                            }
                        }, Modifier.fillMaxWidth())
                    }
                }
                "notices", "pregcal" -> {
                    val list = if (sub == "notices") listOf("20週產檢超聲波（示範日期：1月18日）", "24週糖尿篩查（示範日期：2月15日）", "28週例行檢查（示範日期：3月8日）")
                        else listOf("1月5日・例行產檢覆診", "1月18日・20週超聲波掃描", "2月15日・24週產檢")
                    list.forEach { item ->
                        val checked = item in store.noticesRead.value
                        SectionCard(onClick = { store.noticesRead.value = if (checked) store.noticesRead.value - item else store.noticesRead.value + item }) {
                            Row { Txt(if (checked) "✓ " else "○ ", RefType.s16, RefColors.orangeInk); Txt(item, RefType.s14, RefColors.ink) }
                        }
                    }
                    SecondaryButton("開啟全部行事曆 ›", { store.pushRoute("/proto/calendar") }, Modifier.fillMaxWidth())
                }
                else -> {
                    SectionCard {
                        if (sub == "mum-log") {
                            Txt("今日心情", RefType.s14, RefColors.ink, FontWeight.Medium)
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                listOf("平和", "開心", "疲倦", "緊張").forEach { m -> PillChip(m, mood == m, { mood = m }, Modifier.weight(1f)) }
                            }
                        } else {
                            Txt("食物質地", RefType.s14, RefColors.ink, FontWeight.Medium)
                            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                                listOf("米糊", "菜泥", "果蓉", "碎肉粥").forEach { m -> PillChip(m, mood == m, { mood = m }, Modifier.weight(1f)) }
                            }
                        }
                        RefTextField(input, { input = it }, if (sub == "mum-log") "今日一句話（體重／症狀／心情）" else "食咗啲咩？份量幾多？")
                    }
                    AaPrimaryButton("儲存今日記錄", {
                        store.mumLogSaved.value = "$mood・${input.ifBlank { "已記錄" }}"
                        savedBanner = store.mumLogSaved.value
                        store.showToast("已儲存今日記錄")
                    })
                    savedBanner?.let { msg ->
                        SectionCard(bg = RefColors.successSoft, borderColor = null) { Txt("✓ 已儲存：$msg", RefType.s14, RefColors.successInk, FontWeight.Bold) }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}
