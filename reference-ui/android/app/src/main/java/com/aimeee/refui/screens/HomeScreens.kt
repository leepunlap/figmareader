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
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.i18n.Lang
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun HomeScreen() {
    val store = LocalStore.current
    val lang = store.lang.value
    var page by remember { mutableStateOf(0) }
    val todayDow = 5 // Friday Jan 1 2027 (Mon=1)

    AimeeeScaffold(
        showTopBar = false,
        background = RefColors.pageBg
    ) { mod ->
        Column(
            modifier = mod.verticalScroll(rememberScrollState()).padding(horizontal = RefDim.gutter),
            verticalArrangement = Arrangement.spacedBy(20.dp)
        ) {
            Spacer(Modifier.height(4.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                AvatarDisc(store.profileName.value, RefColors.chipSelectedBg, 46.dp) { store.pushRoute("/proto/me/profile") }
                Spacer(Modifier.width(12.dp))
                Column(Modifier.weight(1f)) {
                    Txt("Hello, ${store.profileName.value}", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("今日想同小朋友去邊度玩？", RefType.s13, RefColors.textSecondary)
                }
                Box(
                    modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard)
                        .border(1.dp, RefColors.chipSelectedBorder, RefShapes.pill)
                        .clickable { store.pushRoute("/proto/hub") }
                        .padding(horizontal = 14.dp, vertical = 8.dp)
                ) {
                    Txt("目錄", RefType.s13, RefColors.orangeInk, FontWeight.Bold)
                }
            }

            Row(
                modifier = Modifier.fillMaxWidth().height(44.dp).clip(RefShapes.pill)
                    .background(RefColors.surfaceCard).border(1.dp, RefColors.hairlineCool, RefShapes.pill)
                    .clickable { store.pushRoute("/proto/search") }
                    .padding(horizontal = 16.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                TabIcon("compass", RefColors.textMuted, Modifier.size(20.dp))
                Spacer(Modifier.width(10.dp))
                Txt("搜尋課程、活動、學校", RefType.s14, RefColors.textSecondary)
            }

            SectionCard(padding = 14.dp) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Txt(if (page == 0) "探索全部服務・第 1 頁" else "更多服務・第 2 頁", RefType.s14, RefColors.ink, FontWeight.Medium, Modifier.weight(1f))
                    Box(
                        modifier = Modifier.size(32.dp).clip(CircleShape).background(RefColors.peachSoft)
                            .clickable { page = if (page == 0) 1 else 0 },
                        contentAlignment = Alignment.Center
                    ) { Txt("‹", RefType.s18, RefColors.orangeInk, FontWeight.Bold) }
                    Spacer(Modifier.width(8.dp))
                    Box(
                        modifier = Modifier.size(32.dp).clip(CircleShape).background(RefColors.peachSoft)
                            .clickable { page = if (page == 0) 1 else 0 },
                        contentAlignment = Alignment.Center
                    ) { Txt("›", RefType.s18, RefColors.orangeInk, FontWeight.Bold) }
                }
                val items = FakeData.modules.filter { it.page == if (page == 0) 1 else 2 }
                for (rowItems in items.chunked(5)) {
                    Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        rowItems.forEach { m ->
                            Column(
                                modifier = Modifier.weight(1f).clip(RefShapes.r12).clickable { store.pushRoute(m.route) }.padding(vertical = 6.dp),
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.spacedBy(6.dp)
                            ) {
                                Box(
                                    modifier = Modifier.size(48.dp).clip(RefShapes.r16).background(RefColors.peachSoft),
                                    contentAlignment = Alignment.Center
                                ) {
                                    Image(
                                        painter = painterResource(drawableRes(m.icon)),
                                        contentDescription = m.labelZh,
                                        modifier = Modifier.size(40.dp),
                                        contentScale = ContentScale.Fit
                                    )
                                }
                                Txt(if (lang == Lang.en) m.labelEn else m.labelZh, RefType.s12, RefColors.ink, maxLines = 1)
                            }
                        }
                        repeat(5 - rowItems.size) { Spacer(Modifier.weight(1f)) }
                    }
                }
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.Center) {
                    for (i in 0 until 2) {
                        Box(
                            modifier = Modifier.padding(horizontal = 4.dp).size(if (i == page) 10.dp else 8.dp)
                                .clip(CircleShape).background(if (i == page) RefColors.tabBarActive else RefColors.chipPlainBorder)
                                .clickable { page = i }
                        )
                    }
                }
            }

            SectionCard(bg = RefColors.surfaceCard, borderColor = null, radiusShape = RefShapes.r20) {
                Box(Modifier.fillMaxWidth().background(vipBannerBrush)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Txt(if (store.userTier.value == "free") "立即開通 VIP" else "目前會員：${store.userTier.value.uppercase()}", RefType.s20, RefColors.ink, FontWeight.Bold)
                            Txt("解鎖更多 AI 顧問次數與專屬親子權益", RefType.s13, RefColors.textSecondary)
                            Box(
                                modifier = Modifier.clip(RefShapes.pill).background(aaCtaBrush)
                                    .clickable { store.pushRoute("/proto/vip") }.padding(horizontal = 18.dp, vertical = 8.dp)
                            ) { Txt("了解詳情", RefType.s13, RefColors.surfaceCard, FontWeight.Bold) }
                        }
                        Image(
                            painter = painterResource(drawableRes("vip_art")),
                            contentDescription = null,
                            modifier = Modifier.size(96.dp),
                            contentScale = ContentScale.Fit
                        )
                    }
                }
            }

            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                SectionTitle("今日重要的事情") {
                    Txt("新增任務 ›", RefType.s13, RefColors.orangeInk, FontWeight.Medium, Modifier.clickable { store.pushRoute("/proto/tasks") })
                }
                Row(modifier = Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    FakeData.taskPack.days.take(3).forEach { d ->
                        SectionCard(modifier = Modifier.width(196.dp), bg = RefColors.peachSoft, borderColor = RefColors.hairline, onClick = { store.pushRoute("/proto/tasks/day/${d.day}") }) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                StatusBadge("第 ${d.day} 天", RefColors.peachActionBg, RefColors.peachActionText)
                                Spacer(Modifier.weight(1f))
                                Txt(d.durationLabel, RefType.s11, RefColors.textSecondary)
                            }
                            Txt(d.title, RefType.s16, RefColors.ink, FontWeight.Bold, maxLines = 2)
                            Txt("開始今日小遊戲 ›", RefType.s12, RefColors.orangeInk, FontWeight.Medium)
                        }
                    }
                    SectionCard(modifier = Modifier.width(140.dp), bg = RefColors.lavenderSoft, borderColor = null, onClick = { store.pushRoute("/proto/tasks") }) {
                        Txt("＋", RefType.s28, RefColors.brandPurple, FontWeight.Bold)
                        Txt("新增任務", RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("去任務中心睇更多", RefType.s12, RefColors.textSecondary)
                    }
                }
            }

            SectionCard(onClick = { store.pushRoute("/proto/calendar") }) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Txt("本週計畫", RefType.s18, RefColors.ink, FontWeight.Bold, Modifier.weight(1f))
                    Txt("查看日程 ›", RefType.s13, RefColors.orangeInk, FontWeight.Medium)
                }
                val weekLabels = listOf("一" to 28, "二" to 29, "三" to 30, "四" to 31, "五" to 1, "六" to 2, "日" to 3)
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    weekLabels.forEachIndexed { idx, pair ->
                        val isToday = (idx + 1) == todayDow
                        Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.weight(1f)) {
                            Txt(pair.first, RefType.s12, RefColors.textSecondary)
                            Box(
                                modifier = Modifier.padding(vertical = 4.dp).size(30.dp)
                                    .clip(CircleShape).background(if (isToday) RefColors.dateBlobPeach else RefColors.surfaceCard),
                                contentAlignment = Alignment.Center
                            ) { Txt("${pair.second}", RefType.s14, if (isToday) RefColors.orangeInk else RefColors.ink, FontWeight.Medium) }
                            if (pair.second == 1 || pair.second == 5) {
                                Box(Modifier.size(5.dp).clip(CircleShape).background(RefColors.eventBarOrange))
                            } else {
                                Spacer(Modifier.height(5.dp))
                            }
                        }
                    }
                }
                val todayEvents = FakeData.calendarEvents.filter { it.day == 1 || it.day == 5 }.take(2)
                todayEvents.forEach { ev ->
                    Row(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.peachSoft).padding(10.dp), verticalAlignment = Alignment.CenterVertically) {
                        Box(Modifier.size(6.dp, 24.dp).clip(RefShapes.r8).background(RefColors.eventBarOrange))
                        Spacer(Modifier.width(10.dp))
                        Column {
                            Txt(ev.title, RefType.s13, RefColors.ink, FontWeight.Medium)
                            Txt(ev.timeLabel, RefType.s11, RefColors.textSecondary)
                        }
                    }
                }
            }

            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                SectionTitle("本週活動") {
                    Txt("全部活動 ›", RefType.s13, RefColors.orangeInk, FontWeight.Medium, Modifier.clickable { store.pushRoute("/proto/play/activities") })
                }
                FakeData.activities.take(3).forEach { a ->
                    SectionCard(onClick = { store.pushRoute("/proto/play/${a.id}") }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            StatusBadge(a.category, RefColors.chipSelectedBg, RefColors.chipSelectedText)
                            Spacer(Modifier.width(8.dp))
                            Txt(a.ageLabel, RefType.s12, RefColors.textSecondary)
                            Spacer(Modifier.weight(1f))
                            Txt("HK$${a.priceHkd}", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                        }
                        Txt(a.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("${a.dateRangeLabel}・${a.location}", RefType.s12, RefColors.textSecondary, maxLines = 1)
                    }
                }
            }

            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                SectionTitle("重點課程") {
                    Txt("全部課程 ›", RefType.s13, RefColors.orangeInk, FontWeight.Medium, Modifier.clickable { store.pushRoute("/proto/courses") })
                }
                FakeData.courses.take(4).chunked(2).forEach { pair ->
                    Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        pair.forEach { c ->
                            SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/courses/course/${c.id}") }) {
                                StatusBadge(districtLabel(c.district), RefColors.peachActionBg, RefColors.peachActionText)
                                Txt(c.title, RefType.s16, RefColors.ink, FontWeight.Bold, maxLines = 2)
                                Txt(c.orgName, RefType.s12, RefColors.textSecondary, maxLines = 1)
                                Txt("HK$${c.priceHkd} / ${c.lessonCount}節", RefType.s14, RefColors.orangeInk, FontWeight.Bold)
                            }
                        }
                        if (pair.size == 1) Spacer(Modifier.weight(1f))
                    }
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}

@Composable
fun SearchScreen() {
    val store = LocalStore.current
    var query by remember { mutableStateOf("") }
    AimeeeScaffold(title = "搜尋", onBack = { store.popRoute() }) { mod ->
        Column(
            modifier = mod.verticalScroll(rememberScrollState()).padding(horizontal = 16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            RefTextField(query, { query = it }, "輸入課程、活動或學校名稱")
            Row(modifier = Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf("陶藝", "音樂", "STEAM", "中西區", "游泳", "幼稚園").forEach { s ->
                    PillChip(s, query == s, { query = if (query == s) "" else s })
                }
            }
            val q = query.trim()
            val cs = FakeData.courses.filter { q.isEmpty() || it.title.contains(q) || it.category.contains(q) || it.orgName.contains(q) || districtLabel(it.district).contains(q) }
            val acts = FakeData.activities.filter { q.isEmpty() || it.title.contains(q) || it.category.contains(q) || it.location.contains(q) || districtLabel(it.district).contains(q) }
            val schs = FakeData.schools.filter { q.isEmpty() || it.name.contains(q) || districtLabel(it.district).contains(q) || it.stage.contains(q) }

            if (cs.isEmpty() && acts.isEmpty() && schs.isEmpty()) {
                EmptyStateCard("搵唔到相關結果", "試下其他關鍵字，或者撳上面嘅建議標籤。")
            }
            if (cs.isNotEmpty()) {
                SectionTitle("課程 (${cs.size})")
                cs.forEach { c ->
                    SectionCard(onClick = { store.pushRoute("/proto/courses/course/${c.id}") }) {
                        Txt(c.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("${c.orgName}・HK$${c.priceHkd}", RefType.s12, RefColors.textSecondary)
                    }
                }
            }
            if (acts.isNotEmpty()) {
                SectionTitle("活動 (${acts.size})")
                acts.forEach { a ->
                    SectionCard(onClick = { store.pushRoute("/proto/play/${a.id}") }) {
                        Txt(a.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("${a.dateRangeLabel}・${a.location}", RefType.s12, RefColors.textSecondary)
                    }
                }
            }
            if (schs.isNotEmpty()) {
                SectionTitle("學校 (${schs.size})")
                schs.forEach { s ->
                    SectionCard(onClick = { store.pushRoute("/proto/schools/${s.id}") }) {
                        Txt(s.name, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("${districtLabel(s.district)}・${s.stage}", RefType.s12, RefColors.textSecondary)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun NotificationsScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "消息通知", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            listOf(
                Triple("課程開課提醒", "兒童創意陶藝班（冬季）將於星期六 10:00 開始", "今日 09:00"),
                Triple("米星到賬通知", "每日簽到獎勵已入賬，可以喺米星商城兌換禮品", "今日 08:00"),
                Triple("姐姐放假申請已批核", "Siti 1月7日 至 1月13日 放假申請已同意", "昨日 18:30")
            ).forEach { (t, sub, d) ->
                SectionCard {
                    Row { Txt(t, RefType.s16, RefColors.ink, FontWeight.Bold, Modifier.weight(1f)); Txt(d, RefType.s11, RefColors.textSecondary) }
                    Txt(sub, RefType.s13, RefColors.textSecondary)
                }
            }
            SecondaryButton("通知設定", { store.pushRoute("/proto/me/settings/notifications") }, Modifier.fillMaxWidth())
            Spacer(Modifier.height(16.dp))
        }
    }
}

@Composable
fun GenericLandingScreen(title: String, description: String) {
    val store = LocalStore.current
    AimeeeScaffold(title = title, onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt(title, RefType.s20, RefColors.ink, FontWeight.Bold)
                Txt(description, RefType.s14, RefColors.textSecondary)
                StatusBadge("本地示範頁面", RefColors.peachActionBg, RefColors.peachActionText)
            }
            SectionCard {
                Txt("你可以喺呢度繼續探索：", RefType.s14, RefColors.ink, FontWeight.Medium)
                MenuLinkRow("瀏覽課程", { store.pushRoute("/proto/courses") })
                MenuLinkRow("打開完整目錄", { store.pushRoute("/proto/hub") })
            }
            AaPrimaryButton("返回首頁", { store.navigateRoot("/proto/home") })
        }
    }
}
