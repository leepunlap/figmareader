package com.aimeee.refui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.data.CoursesItem
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun CoursesScreen(tabParam: String?) {
    val store = LocalStore.current
    val initialIdx = when (tabParam) {
        "org", "機構", "0" -> 0
        "activity", "activities", "活動", "2" -> 2
        else -> 1
    }
    var tab by remember(tabParam) { mutableStateOf(initialIdx) }
    var district by remember { mutableStateOf("all") }
    var sheet by remember { mutableStateOf<String?>(null) }

    val districtOptions = listOf(
        "all" to "全部地區",
        "central_and_western" to "中西區 (central_and_western)",
        "wan_chai" to "灣仔區",
        "kowloon_city" to "九龍城區",
        "eastern" to "東區",
        "southern" to "南區",
        "yau_tsim_mong" to "油尖旺區",
        "港島" to "港島（中西/灣仔/東/南區）"
    )
    val hkIsland = listOf("central_and_western", "wan_chai", "eastern", "southern")
    fun matchesDistrict(d: String): Boolean = when (district) {
        "all" -> true
        "港島" -> d in hkIsland
        else -> d == district
    }

    AimeeeScaffold(
        title = "發現",
        onBack = { store.popRoute() },
        showHubButton = true,
        overlay = {
            when (sheet) {
                "district" -> SheetOverlay({ sheet = null }) {
                    Txt("選擇地區", RefType.s20, RefColors.ink, FontWeight.Bold)
                    districtOptions.forEach { (key, label) ->
                        Row(
                            modifier = Modifier.fillMaxWidth().clip(RefShapes.r12)
                                .background(if (district == key) RefColors.chipSelectedBg else RefColors.peachSoft)
                                .clickable { district = key; sheet = null }.padding(14.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Txt(label, RefType.s14, if (district == key) RefColors.chipSelectedText else RefColors.ink, modifier = Modifier.weight(1f), maxLines = 2)
                        }
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SegmentedPills(listOf("機構", "課程", "活動"), tab, { tab = it })
            Row(modifier = Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                val dLabel = if (district == "all") "地區" else districtOptions.first { it.first == district }.second.substringBefore(" (")
                PillChip("$dLabel ▾", district != "all", { sheet = "district" })
                PillChip("課程比較", false, { store.pushRoute("/proto/courses/compare") })
                PillChip("學校", false, { store.pushRoute("/proto/schools") })
                PillChip("比賽", false, { store.pushRoute("/proto/matches") })
            }

            when (tab) {
                0 -> {
                    val orgNames = FakeData.courses.map { it.orgName }.distinct()
                    orgNames.forEachIndexed { idx, name ->
                        val orgCourses = FakeData.courses.filter { it.orgName == name }
                        SectionCard(onClick = { store.pushRoute("/proto/courses/org/org${idx + 1}") }) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                AvatarDisc(name, RefColors.peachSoft, 44.dp)
                                Spacer(Modifier.width(12.dp))
                                Column(Modifier.weight(1f)) {
                                    Txt(name, RefType.s16, RefColors.ink, FontWeight.Bold)
                                    Txt(orgCourses.first().tag + "・示範認證機構", RefType.s12, RefColors.textSecondary)
                                }
                                StatusBadge("${orgCourses.size} 個課程")
                            }
                        }
                    }
                }
                1 -> {
                    val filtered = FakeData.courses.filter { matchesDistrict(it.district) }
                    if (filtered.isEmpty()) {
                        EmptyStateCard("呢個地區暫時冇課程", "試下切去中西區或者全部地區睇睇。", "清除地區篩選", { district = "all" })
                    }
                    filtered.forEach { c ->
                        CourseRowCard(c)
                    }
                    Txt("註：中西區課程使用 district = central_and_western，可直接用地區篩選驗證。", RefType.s12, RefColors.textSecondary)
                }
                else -> {
                    FakeData.activities.forEach { a ->
                        SectionCard(onClick = { store.pushRoute("/proto/play/${a.id}") }) {
                            Row { StatusBadge(a.category); Spacer(Modifier.weight(1f)); Txt("HK$${a.priceHkd}", RefType.s16, RefColors.orangeInk, FontWeight.Bold) }
                            Txt(a.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt("${a.dateRangeLabel}・${a.location}", RefType.s12, RefColors.textSecondary)
                        }
                    }
                    SecondaryButton("開啟完整活動列表（4 篩選）", { store.pushRoute("/proto/play/activities") }, Modifier.fillMaxWidth())
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun CourseRowCard(c: CoursesItem) {
    val store = LocalStore.current
    SectionCard(onClick = { store.pushRoute("/proto/courses/course/${c.id}") }) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            StatusBadge(districtLabel(c.district), RefColors.peachActionBg, RefColors.peachActionText)
            Spacer(Modifier.width(6.dp))
            StatusBadge(c.category, RefColors.lavenderSoft, RefColors.scriptPurple)
            Spacer(Modifier.weight(1f))
            Txt("HK$${c.priceHkd}", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
        }
        Txt(c.title, RefType.s16, RefColors.ink, FontWeight.Bold)
        Txt("${c.orgName}・${c.lessonCount} 節（HK$${c.perLessonHkd}/節）", RefType.s12, RefColors.textSecondary)
        Txt(c.scheduleText, RefType.s12, RefColors.textSecondary)
    }
}

@Composable
fun CourseDetailScreen(id: String) {
    val store = LocalStore.current
    val course = FakeData.courses.firstOrNull { it.id == id } ?: FakeData.courses.first()
    var tab by remember(course.id) { mutableStateOf(0) }
    val orgNames = FakeData.courses.map { it.orgName }.distinct()
    val orgIdx = orgNames.indexOf(course.orgName).coerceAtLeast(0)

    AimeeeScaffold(
        title = "課程詳情",
        onBack = { store.popRoute() },
        ownFooter = {
            AaPrimaryButton("立即預約 · HK$${course.priceHkd}", {
                store.pushRoute("/proto/play/${course.id}/enroll?kind=course")
            })
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Column(
                modifier = Modifier.fillMaxWidth().clip(RefShapes.r24).background(aaCtaBrush).padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                Row(verticalAlignment = Alignment.Bottom) {
                    Txt("HK$${course.priceHkd} / ${course.lessonCount}節", RefType.s28, RefColors.surfaceCard, FontWeight.Bold)
                    Spacer(Modifier.width(10.dp))
                    Box(Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard.copy(alpha = 0.24f)).padding(horizontal = 10.dp, vertical = 4.dp)) {
                        Txt("HK$${course.perLessonHkd}/節", RefType.s12, RefColors.surfaceCard, FontWeight.Bold)
                    }
                }
                Txt("原價 HK$${course.priceHkd * 12 / 10}", RefType.s14, RefColors.surfaceCard.copy(alpha = 0.85f), decoration = TextDecoration.LineThrough)
                Txt(course.title, RefType.s22, RefColors.surfaceCard, FontWeight.Bold)
                Txt("${course.tag}・${districtLabel(course.district)}・${course.category}", RefType.s13, RefColors.surfaceCard)
            }

            SegmentedPills(listOf("課程", "課表", "機構"), tab, { tab = it })
            when (tab) {
                0 -> {
                    SectionCard {
                        Txt("課程介紹", RefType.s18, RefColors.ink, FontWeight.Bold)
                        Txt("由「${course.orgName}」設計嘅${course.category}課程，透過小班互動同動手練習，等小朋友喺輕鬆環境建立自信同興趣。", RefType.s14, RefColors.ink)
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            StatusBadge(course.tag, RefColors.chipSelectedBg, RefColors.chipSelectedText)
                            StatusBadge(course.category, RefColors.lavenderSoft, RefColors.scriptPurple)
                        }
                    }
                    SectionCard {
                        Txt("上課安排", RefType.s18, RefColors.ink, FontWeight.Bold)
                        Txt(course.scheduleText, RefType.s14, RefColors.textSecondary)
                        Txt("地區：${districtLabel(course.district)}", RefType.s14, RefColors.textSecondary)
                    }
                }
                1 -> {
                    SectionCard {
                        Txt("課表（示範節次）", RefType.s18, RefColors.ink, FontWeight.Bold)
                        for (i in 1..course.lessonCount.coerceAtMost(5)) {
                            Row(Modifier.fillMaxWidth().padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                                StatusBadge("第 ${i} 節")
                                Spacer(Modifier.width(10.dp))
                                Column {
                                    Txt(course.scheduleText, RefType.s13, RefColors.ink, FontWeight.Medium)
                                    Txt("課堂主題：${course.tag}練習 $i", RefType.s12, RefColors.textSecondary)
                                }
                            }
                            if (i < course.lessonCount.coerceAtMost(5)) LineDivider()
                        }
                    }
                }
                else -> {
                    SectionCard(onClick = { store.pushRoute("/proto/courses/org/org${orgIdx + 1}") }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            AvatarDisc(course.orgName, RefColors.peachSoft, 48.dp)
                            Spacer(Modifier.width(12.dp))
                            Column(Modifier.weight(1f)) {
                                Txt(course.orgName, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("查看機構全部課程 ›", RefType.s12, RefColors.orangeInk)
                            }
                        }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun OrgDetailScreen(id: String) {
    val store = LocalStore.current
    val orgNames = FakeData.courses.map { it.orgName }.distinct()
    val orgName = if (id.startsWith("org")) {
        val idx = id.removePrefix("org").toIntOrNull()?.minus(1) ?: 0
        orgNames.getOrElse(idx.coerceIn(0, orgNames.lastIndex)) { orgNames.first() }
    } else {
        orgNames.firstOrNull { it == id } ?: orgNames.first()
    }
    val orgCourses = FakeData.courses.filter { it.orgName == orgName }
    val orgActs = FakeData.activities.filter { it.orgName == orgName }
    var tab by remember(orgName) { mutableStateOf(0) }

    AimeeeScaffold(title = "機構詳情", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AvatarDisc(orgName, RefColors.chipSelectedBg, 56.dp)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Txt(orgName, RefType.s20, RefColors.ink, FontWeight.Bold)
                        StatusBadge("✓ 已核實機構（示範）")
                    }
                }
                Txt("呢個機構提供多元化親子及兒童課程，重視小班互動同安全學習環境（本地假資料描述）。", RefType.s13, RefColors.textSecondary)
            }
            SegmentedPills(listOf("課程 (${orgCourses.size})", "活動 (${orgActs.size})"), tab, { tab = it })
            if (tab == 0) {
                orgCourses.forEach { CourseRowCard(it) }
            } else {
                val acts = if (orgActs.isNotEmpty()) orgActs else FakeData.activities.take(2)
                acts.forEach { a ->
                    SectionCard(onClick = { store.pushRoute("/proto/play/${a.id}") }) {
                        Txt(a.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt(a.dateRangeLabel, RefType.s12, RefColors.textSecondary)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun CompareScreen() {
    val store = LocalStore.current
    var aId by remember { mutableStateOf(FakeData.courses[0].id) }
    var bId by remember { mutableStateOf(FakeData.courses[1].id) }
    val a = FakeData.courses.first { it.id == aId }
    val b = FakeData.courses.first { it.id == bId }

    AimeeeScaffold(title = "課程比較", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Column(Modifier.weight(1f)) {
                    Txt("課程 A", RefType.s12, RefColors.textSecondary)
                    Row(Modifier.horizontalScroll(rememberScrollState())) {
                        FakeData.courses.forEach { PillChip(it.tag, it.id == aId, { aId = it.id }) }
                    }
                }
                Column(Modifier.weight(1f)) {
                    Txt("課程 B", RefType.s12, RefColors.textSecondary)
                    Row(Modifier.horizontalScroll(rememberScrollState())) {
                        FakeData.courses.forEach { PillChip(it.tag, it.id == bId, { bId = it.id }) }
                    }
                }
            }
            SectionCard {
                Row {
                    Spacer(Modifier.weight(0.7f))
                    Txt(a.tag, RefType.s13, RefColors.orangeInk, FontWeight.Bold, Modifier.weight(1f), maxLines = 2)
                    Txt(b.tag, RefType.s13, RefColors.orangeInk, FontWeight.Bold, Modifier.weight(1f), maxLines = 2)
                }
                LineDivider()
                val rows = listOf(
                    listOf("課程名稱", a.title, b.title),
                    listOf("學費", "HK$${a.priceHkd}", "HK$${b.priceHkd}"),
                    listOf("節數", "${a.lessonCount} 節", "${b.lessonCount} 節"),
                    listOf("每節均價", "HK$${a.perLessonHkd}", "HK$${b.perLessonHkd}"),
                    listOf("地區", districtLabel(a.district), districtLabel(b.district)),
                    listOf("時間", a.scheduleText, b.scheduleText)
                )
                rows.forEach { r ->
                    Row(Modifier.padding(vertical = 4.dp)) {
                        Txt(r[0], RefType.s13, RefColors.textSecondary, modifier = Modifier.weight(0.7f))
                        Txt(r[1], RefType.s12, RefColors.ink, modifier = Modifier.weight(1f))
                        Txt(r[2], RefType.s12, RefColors.ink, modifier = Modifier.weight(1f))
                    }
                }
            }
            AaPrimaryButton("查看課程 A 詳情", { store.pushRoute("/proto/courses/course/${a.id}") })
            SecondaryButton("查看課程 B 詳情", { store.pushRoute("/proto/courses/course/${b.id}") }, Modifier.fillMaxWidth())
        }
    }
}

@Composable
fun ActivitiesListScreen() {
    val store = LocalStore.current
    var sheet by remember { mutableStateOf<String?>(null) }
    var timeFilter by remember { mutableStateOf("all") }
    var catFilter by remember { mutableStateOf("all") }
    var customFilter by remember { mutableStateOf("all") }
    var sortBy by remember { mutableStateOf("default") }

    val filteredBase = FakeData.activities.filter { a ->
        val timeOk = when (timeFilter) {
            "weekend" -> a.dateRangeLabel.contains("01/17") || a.dateRangeLabel.contains("01/31")
            "empty" -> false
            else -> true
        }
        val catOk = catFilter == "all" || a.category == catFilter
        val customOk = when (customFilter) {
            "open" -> a.isRegisterable
            "handcraft" -> a.category == "手作" || a.category == "生活"
            "empty" -> false
            else -> true
        }
        timeOk && catOk && customOk
    }
    val list = when (sortBy) {
        "priceAsc" -> filteredBase.sortedBy { it.priceHkd }
        "priceDesc" -> filteredBase.sortedByDescending { it.priceHkd }
        else -> filteredBase
    }

    AimeeeScaffold(
        title = "親子活動",
        onBack = { store.popRoute() },
        overlay = {
            when (sheet) {
                "time" -> SheetOverlay({ sheet = null }) {
                    Txt("時間", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all" to "全部時間", "weekend" to "本週末檔期", "empty" to "無匹配檔期（示範空狀態）").forEach { (k, l) ->
                        PillChip(l, timeFilter == k, { timeFilter = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "cat" -> SheetOverlay({ sheet = null }) {
                    Txt("分類", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all", "手作", "戶外", "音樂", "生活").forEach { k ->
                        PillChip(if (k == "all") "全部" else k, catFilter == k, { catFilter = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "custom" -> SheetOverlay({ sheet = null }) {
                    Txt("自選條件", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all" to "全部", "open" to "只睇可報名", "handcraft" to "手作／生活", "empty" to "無匹配自選（示範空狀態）").forEach { (k, l) ->
                        PillChip(l, customFilter == k, { customFilter = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "sort" -> SheetOverlay({ sheet = null }) {
                    Txt("排序", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("default" to "預設排序", "priceAsc" to "價錢：低至高", "priceDesc" to "價錢：高至低").forEach { (k, l) ->
                        PillChip(l, sortBy == k, { sortBy = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                PillChip("時間" + if (timeFilter != "all") " •" else "", timeFilter != "all", { sheet = "time" }, Modifier.weight(1f))
                PillChip("分類" + if (catFilter != "all") " •" else "", catFilter != "all", { sheet = "cat" }, Modifier.weight(1f))
                PillChip("自選" + if (customFilter != "all") " •" else "", customFilter != "all", { sheet = "custom" }, Modifier.weight(1f))
                PillChip("排序" + if (sortBy != "default") " •" else "", sortBy != "default", { sheet = "sort" }, Modifier.weight(1f))
            }
            Txt("共 ${list.size} 個活動", RefType.s12, RefColors.textSecondary)
            if (list.isEmpty()) {
                EmptyStateCard("空狀態：暫時冇符合條件嘅活動", "放寬啲篩選條件再試下啦。", "清除篩選", {
                    timeFilter = "all"; catFilter = "all"; customFilter = "all"; sortBy = "default"
                })
            }
            list.forEach { a ->
                SectionCard(onClick = { store.pushRoute("/proto/play/${a.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        StatusBadge(a.category, RefColors.chipSelectedBg, RefColors.chipSelectedText)
                        Spacer(Modifier.width(8.dp))
                        Txt(a.ageLabel, RefType.s12, RefColors.textSecondary)
                        Spacer(Modifier.weight(1f))
                        Txt("HK$${a.priceHkd}", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                    }
                    Txt(a.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt("活動日期：${a.dateRangeLabel}", RefType.s13, RefColors.ink)
                    Txt(a.location, RefType.s12, RefColors.textSecondary)
                    if (a.deadlineLabel.isNotBlank()) {
                        Txt("報名截止：${a.deadlineLabel}", RefType.s12, RefColors.danger)
                    } else {
                        StatusBadge("報名已截止 / 未開放", RefColors.inputBg, RefColors.textSecondary)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun PlayDetailScreen(id: String) {
    val store = LocalStore.current
    val a = FakeData.activities.firstOrNull { it.id == id } ?: FakeData.activities.first()
    var tab by remember(a.id) { mutableStateOf(0) }
    var previewClosed by remember(a.id) { mutableStateOf(!a.isRegisterable) }
    val canReg = !previewClosed

    AimeeeScaffold(
        title = "活動詳情",
        onBack = { store.popRoute() },
        ownFooter = {
            Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                if (!canReg) Txt("此活動目前暫未開放報名（可撳上方預覽掣切換）", RefType.s12, RefColors.textSecondary)
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    SecondaryButton("聯絡", { store.showToast("示範：聯絡主辦機構 ${a.orgName}") })
                    AaPrimaryButton(if (canReg) "報名" else "暫停報名", { store.pushRoute("/proto/play/${a.id}/enroll") }, Modifier.weight(1f), enabled = canReg)
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Box(
                modifier = Modifier.fillMaxWidth().height(148.dp).clip(RefShapes.r24).background(peachBandBrush).padding(20.dp),
                contentAlignment = Alignment.BottomStart
            ) {
                Column {
                    StatusBadge(a.category, RefColors.surfaceCard, RefColors.peachActionText)
                    Spacer(Modifier.height(6.dp))
                    Txt(a.title, RefType.s22, RefColors.surfaceCard, FontWeight.Bold)
                }
            }
            SectionCard {
                Txt(a.title, RefType.s20, RefColors.ink, FontWeight.Bold)
                Txt("日期：${a.dateRangeLabel}", RefType.s14, RefColors.ink)
                Txt("地點：${a.location}（${districtLabel(a.district)}）", RefType.s14, RefColors.textSecondary)
                Txt("主辦：${a.orgName}・適合 ${a.ageLabel}", RefType.s13, RefColors.textSecondary)
                SecondaryButton("預覽：切換報名狀態（目前：${if (canReg) "可報名" else "不可報名"}）", { previewClosed = !previewClosed }, Modifier.fillMaxWidth(), height = 36.dp)
            }
            SegmentedPills(listOf("活動介紹", "收費", "日程表", "參加須知"), tab, { tab = it })
            when (tab) {
                0 -> SectionCard {
                    Txt("活動介紹", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt("親子一齊參加嘅「${a.title}」，由專業導師帶領，節奏輕鬆、鼓勵小朋友自由創作同探索。適合 ${a.ageLabel} 家庭。", RefType.s14, RefColors.ink)
                }
                1 -> SectionCard {
                    Txt("收費詳情", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Row(verticalAlignment = Alignment.Bottom) {
                        Txt("HK$${a.priceHkd}", RefType.s28, RefColors.orangeInk, FontWeight.Bold)
                        Spacer(Modifier.width(8.dp))
                        Txt("/ 每組家庭", RefType.s14, RefColors.textSecondary)
                    }
                    Txt("費用包含材料費及導師費（示範收費資料）。", RefType.s12, RefColors.textSecondary)
                }
                2 -> SectionCard {
                    Txt("日程表", RefType.s18, RefColors.ink, FontWeight.Bold)
                    listOf("10:00 集合及簡介", "10:15 導師示範與親子創作", "11:30 作品分享及大合照", "12:00 活動完結").forEach {
                        Txt(it, RefType.s14, RefColors.ink, modifier = Modifier.padding(vertical = 4.dp))
                    }
                }
                else -> SectionCard {
                    Txt("參加須知", RefType.s18, RefColors.ink, FontWeight.Bold)
                    Txt("• 請提早 10 分鐘到場報到\n• 穿著輕便衣物\n• 如需取消請最少提前 48 小時聯絡（示範條款）", RefType.s14, RefColors.textSecondary)
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun MatchesListScreen() {
    val store = LocalStore.current
    val categories = listOf("全部") + FakeData.matches.map { it.category }.distinct()
    var catIdx by remember { mutableStateOf(0) }
    var sheet by remember { mutableStateOf<String?>(null) }
    var sortBy by remember { mutableStateOf("default") }
    var holidayFilter by remember { mutableStateOf("all") }

    val base = FakeData.matches.filter { (catIdx == 0 || it.category == categories[catIdx]) &&
        when (holidayFilter) {
            "weekend" -> it.datesLabel.contains("日") || it.datesLabel.contains("02/14")
            "empty" -> false
            else -> true
        } }
    val list = when (sortBy) {
        "priceAsc" -> base.sortedBy { it.priceHkd }
        "priceDesc" -> base.sortedByDescending { it.priceHkd }
        else -> base
    }

    AimeeeScaffold(
        title = "比賽",
        onBack = { store.popRoute() },
        showHubButton = true,
        overlay = {
            when (sheet) {
                "sort" -> SheetOverlay({ sheet = null }) {
                    Txt("排序", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("default" to "預設排序", "priceAsc" to "報名費：低至高", "priceDesc" to "報名費：高至低").forEach { (k, l) ->
                        PillChip(l, sortBy == k, { sortBy = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "holiday" -> SheetOverlay({ sheet = null }) {
                    Txt("節假日篩選", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all" to "全部檔期", "weekend" to "週末／節假日檔期", "empty" to "非假日限定（示範空狀態）").forEach { (k, l) ->
                        PillChip(l, holidayFilter == k, { holidayFilter = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(modifier = Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                categories.forEachIndexed { i, c -> PillChip(c, catIdx == i, { catIdx = i }) }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                PillChip("排序${if (sortBy != "default") " •" else ""}", sortBy != "default", { sheet = "sort" })
                PillChip("節假日${if (holidayFilter != "all") " •" else ""}", holidayFilter != "all", { sheet = "holiday" })
                PillChip("我的比賽 ›", false, { store.pushRoute("/proto/matches/mine") })
            }
            if (list.isEmpty()) {
                EmptyStateCard("呢個篩選下暫時冇比賽", "清除篩選就可以睇返全部比賽。", "清除篩選", { catIdx = 0; holidayFilter = "all"; sortBy = "default" })
            }
            list.forEach { m ->
                SectionCard(onClick = { store.pushRoute("/proto/matches/${m.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        StatusBadge(m.category)
                        Spacer(Modifier.width(8.dp))
                        StatusBadge(if (m.isOpen) "報名中" else "已結束", if (m.isOpen) RefColors.successSoft else RefColors.inputBg, if (m.isOpen) RefColors.successInk else RefColors.textSecondary)
                        Spacer(Modifier.weight(1f))
                        Txt(if (m.priceHkd == 0) "免費" else "HK$${m.priceHkd}", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                    }
                    Txt(m.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt(m.datesLabel, RefType.s12, RefColors.textSecondary)
                    Txt(m.location, RefType.s12, RefColors.textSecondary)
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun MatchDetailScreen(id: String, stateParam: String?) {
    val store = LocalStore.current
    val m = FakeData.matches.firstOrNull { it.id == id } ?: FakeData.matches.first()
    var openOverride by remember(m.id, stateParam) { mutableStateOf(stateParam?.let { it == "open" } ?: m.isOpen) }

    AimeeeScaffold(
        title = "比賽詳情",
        onBack = { store.popRoute() },
        ownFooter = if (openOverride) ({
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                SecondaryButton("致電", { store.showToast("示範：致電主辦機構查詢") }, height = 44.dp)
                SecondaryButton("查詢", { store.showToast("示範：已開啟查詢對話（假資料）") }, height = 44.dp)
                AaPrimaryButton("報名", { store.pushRoute("/proto/matches/${m.id}/enroll") }, Modifier.weight(1f), height = 44.dp)
            }
        }) else null
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row {
                    StatusBadge(m.category, RefColors.chipSelectedBg, RefColors.chipSelectedText)
                    Spacer(Modifier.width(8.dp))
                    StatusBadge(if (openOverride) "報名中" else "已結束", if (openOverride) RefColors.successSoft else RefColors.inputBg, if (openOverride) RefColors.successInk else RefColors.textSecondary)
                }
                Txt(m.title, RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt("主辦：${m.orgName}", RefType.s13, RefColors.textSecondary)
            }
            if (!openOverride) {
                SectionCard(bg = RefColors.inputBg, borderColor = null) {
                    Txt("報名已結束", RefType.s16, RefColors.textSecondary, FontWeight.Bold)
                    Txt("呢個比賽已經截標或完結，你可以睇吓其他開放緊嘅比賽。", RefType.s13, RefColors.textSecondary)
                    SecondaryButton("返回比賽列表", { store.navigateRoot("/proto/matches") }, Modifier.fillMaxWidth())
                }
            }
            SectionCard {
                Txt("預覽狀態切換", RefType.s13, RefColors.textSecondary)
                SegmentedPills(listOf("開放報名", "已結束"), if (openOverride) 0 else 1, { openOverride = it == 0 }, stripHeight = 42.dp)
            }
            SectionCard {
                Txt("賽事資訊", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("比賽日期：${m.datesLabel}", RefType.s14, RefColors.ink)
                Txt("比賽地點：${m.location}", RefType.s14, RefColors.ink)
                Txt("參賽年齡：${m.ageLabel}", RefType.s14, RefColors.ink)
                Txt("報名費：${if (m.priceHkd == 0) "免費" else "HK$${m.priceHkd}"}", RefType.s16, RefColors.orangeInk, FontWeight.Bold)
            }
            SectionCard {
                Txt("比賽介紹", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("「${m.title}」由${m.orgName}主辦，鼓勵小朋友喺輕鬆氣氛下展現創意同才華，每組參賽者都會獲發參與證書。", RefType.s14, RefColors.ink)
            }
            SectionCard {
                Txt("報名須知", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("• 每位參賽者只可選報一個年齡組別\n• 成功報名後可於「我的比賽」查看二維碼入場券\n• 比賽當日請攜同有效電子票券（示範須知）", RefType.s14, RefColors.ink)
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun SchoolsListScreen() {
    val store = LocalStore.current
    var sheet by remember { mutableStateOf<String?>(null) }
    var stage by remember { mutableStateOf("all") }
    var district by remember { mutableStateOf("all") }
    var band by remember { mutableStateOf("all") }

    val list = FakeData.schools.filter { s ->
        (stage == "all" || s.stage == stage) && (district == "all" || s.district == district) && (band == "all" || s.band == band)
    }

    AimeeeScaffold(
        title = "學校",
        onBack = { store.popRoute() },
        overlay = {
            when (sheet) {
                "stage" -> SheetOverlay({ sheet = null }) {
                    Txt("階段", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all" to "全部階段", "幼稚園" to "幼稚園", "國際學校" to "國際學校", "小學" to "小學（示範空結果）").forEach { (k, l) ->
                        PillChip(l, stage == k, { stage = k; band = "all"; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "district" -> SheetOverlay({ sheet = null }) {
                    Txt("地區", RefType.s20, RefColors.ink, FontWeight.Bold)
                    listOf("all" to "全部地區", "central_and_western" to "中西區", "wan_chai" to "灣仔區", "kowloon_city" to "九龍城區").forEach { (k, l) ->
                        PillChip(l, district == k, { district = k; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                    }
                }
                "band" -> SheetOverlay({ sheet = null }) {
                    Txt("校網 / 自選", RefType.s20, RefColors.ink, FontWeight.Bold)
                    if (stage == "all") {
                        Txt("請先選擇階段後，才能查看相應校網", RefType.s14, RefColors.warningText)
                        SecondaryButton("選擇「幼稚園」階段", { stage = "幼稚園" }, Modifier.fillMaxWidth())
                    } else {
                        Txt("目前階段：$stage", RefType.s13, RefColors.textSecondary)
                        val bands = listOf("all") + FakeData.schools.filter { it.stage == stage }.map { it.band }.distinct()
                        bands.forEach { b ->
                            PillChip(if (b == "all") "全部類別" else b, band == b, { band = b; sheet = null }, Modifier.fillMaxWidth(), 42.dp)
                        }
                    }
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                PillChip("階段" + if (stage != "all") " •" else "", stage != "all", { sheet = "stage" }, Modifier.weight(1f))
                PillChip("地區" + if (district != "all") " •" else "", district != "all", { sheet = "district" }, Modifier.weight(1f))
                PillChip("校網" + if (band != "all") " •" else "", band != "all", { sheet = "band" }, Modifier.weight(1f))
            }
            Txt("校網篩選提示：揀咗「階段」之後，校網選項就會開放。", RefType.s12, RefColors.textSecondary)
            if (list.isEmpty()) {
                EmptyStateCard("冇符合篩選嘅學校", "清除篩選睇返全部學校。", "清除篩選", { stage = "all"; district = "all"; band = "all" })
            }
            list.forEach { s ->
                SectionCard(onClick = { store.pushRoute("/proto/schools/${s.id}") }) {
                    Row {
                        StatusBadge(s.stage, RefColors.lavenderSoft, RefColors.scriptPurple)
                        Spacer(Modifier.width(6.dp))
                        StatusBadge(s.band)
                    }
                    Txt(s.name, RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt("${districtLabel(s.district)}・${s.address}", RefType.s12, RefColors.textSecondary)
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun SchoolDetailScreen(id: String) {
    val store = LocalStore.current
    val s = FakeData.schools.firstOrNull { it.id == id } ?: FakeData.schools.first()
    AimeeeScaffold(title = "學校詳情", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    StatusBadge(s.stage, RefColors.lavenderSoft, RefColors.scriptPurple)
                    StatusBadge(s.band)
                    StatusBadge(districtLabel(s.district), RefColors.peachActionBg, RefColors.peachActionText)
                }
                Txt(s.name, RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt(s.address, RefType.s14, RefColors.textSecondary)
            }
            SectionCard {
                Txt("學校資訊（示範）", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("教學階段：${s.stage}\n辦學類別：${s.band}\n地區：${districtLabel(s.district)}", RefType.s14, RefColors.ink)
            }
            AaPrimaryButton("聯絡學校（示範）", { store.showToast("示範：已準備致電／電郵學校（無真實聯絡）") })
            SecondaryButton("返回學校列表", { store.navigateRoot("/proto/schools") }, Modifier.fillMaxWidth())
        }
    }
}
