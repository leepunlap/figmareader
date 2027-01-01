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
fun MeScreen() {
    val store = LocalStore.current
    var showLogout by remember { mutableStateOf(false) }
    val householdKids = store.childrenList.value.filter { it.isHousehold }
    val pct = store.familyCompletion.value

    AimeeeScaffold(
        title = "",
        showTopBar = false,
        background = RefColors.pageBg,
        overlay = {
            if (showLogout) {
                CenterOverlay({ showLogout = false }) {
                    Txt("確定登出？", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("登出後會去到登入頁（示範，不會刪除任何本地資料）。", RefType.s14, RefColors.textSecondary)
                    AaPrimaryButton("確定登出", {
                        showLogout = false
                        store.loggedIn.value = false
                        store.navigateRoot("/proto/sign-in")
                    }, solidColor = RefColors.danger)
                    SecondaryButton("取消", { showLogout = false }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Column(modifier = Modifier.fillMaxWidth().background(meBandBrush).padding(horizontal = 20.dp, vertical = 12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("在這裡", RefType.s22, RefColors.meTitleBrown, FontWeight.Bold)
                        Txt("收藏家的每一份陪伴", RefType.s22, RefColors.meTitleBrown, FontWeight.Bold)
                    }
                    Image(
                        painter = painterResource(drawableRes("me_hero")),
                        contentDescription = null,
                        modifier = Modifier.size(88.dp),
                        contentScale = ContentScale.Fit
                    )
                    Spacer(Modifier.width(6.dp))
                    Box(
                        modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard)
                            .clickable { store.pushRoute("/proto/hub") }.padding(horizontal = 12.dp, vertical = 6.dp)
                    ) { Txt("目錄", RefType.s12, RefColors.orangeInk, FontWeight.Bold) }
                }
                Spacer(Modifier.height(8.dp))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        modifier = Modifier.size(80.dp).clip(CircleShape).background(RefColors.surfaceCard)
                            .border(3.dp, RefColors.surfaceCard, CircleShape)
                            .clickable { store.pushRoute("/proto/me/profile") },
                        contentAlignment = Alignment.Center
                    ) { Txt(store.profileName.value.take(1), RefType.s34, RefColors.orangeInk, FontWeight.Bold) }
                    Spacer(Modifier.width(14.dp))
                    Row(
                        modifier = Modifier.height(40.dp).clip(RefShapes.pill).background(RefColors.surfaceCard)
                            .clickable { store.pushRoute("/proto/me/family/invite") }.padding(horizontal = 18.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Txt("＋ 邀請家人", RefType.s14, RefColors.ink, FontWeight.Medium, maxLines = 1)
                    }
                }
                Spacer(Modifier.height(8.dp))
            }

            Column(modifier = Modifier.padding(horizontal = RefDim.gutter), verticalArrangement = Arrangement.spacedBy(14.dp)) {
                SectionCard(radiusShape = RefShapes.r24, borderColor = null, onClick = { store.pushRoute("/proto/home/family-members") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        AvatarDisc("家", RefColors.peachActionBg, 40.dp)
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt("我的家庭成員", RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt("${householdKids.size}個小朋友", RefType.s12, RefColors.textSecondary)
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                            householdKids.take(3).forEach { k ->
                                AvatarDisc(k.name, avatarTint(k.tint), 32.dp)
                            }
                        }
                    }
                }

                SectionCard(borderColor = RefColors.meWarmBorder) {
                    Row {
                        Txt("家庭信息完成度", RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                        Txt("$pct%", RefType.s16, RefColors.orangeInk, FontWeight.Bold)
                    }
                    Box(Modifier.fillMaxWidth().height(8.dp).clip(RefShapes.pill).background(RefColors.peachSoft)) {
                        Box(Modifier.fillMaxWidth(pct / 100f).fillMaxHeight().clip(RefShapes.pill).background(aaCtaBrush))
                    }
                    AaPrimaryButton(if (pct < 100) "補充家庭信息" else "我的家庭信息", { store.pushRoute("/proto/account/area") })
                }

                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Txt("會員權益", RefType.s18, RefColors.ink, FontWeight.Bold)
                            Txt("目前會員：${store.userTier.value.uppercase()}・解鎖更多親子與 AI 功能", RefType.s12, RefColors.textSecondary)
                        }
                    }
                    SecondaryButton(if (store.userTier.value == "free") "立即開通 / 睇全部權益" else "管理會員權益", { store.pushRoute("/proto/vip") }, Modifier.fillMaxWidth())
                }

                SectionCard(padding = 0.dp, radiusShape = RefShapes.r24) {
                    val rows = listOf(
                        Triple("消息通知", "/proto/notifications", "訊"),
                        Triple("我的活動和比賽", "/proto/matches/mine", "賽"),
                        Triple("我的收藏", "/proto/me/favorites", "藏"),
                        Triple("我的米星", "/proto/stars", "星"),
                        Triple("我的文件", "/proto/me/documents", "文"),
                        Triple("我的任務包", "/proto/tasks/mine", "任"),
                        Triple("核銷", "toast:roundTwo", "核"),
                        Triple("邀請好友", "/proto/invite", "邀"),
                        Triple("合作與夥伴", "/proto/me/partner", "夥"),
                        Triple("設定", "/proto/me/settings", "設")
                    )
                    rows.forEachIndexed { idx, (label, route, icon) ->
                        if (idx > 0) DashedDivider()
                        Row(
                            modifier = Modifier.fillMaxWidth().height(64.dp).clickable {
                                if (route.startsWith("toast:")) store.showToast("核銷功能稍後開放（round-two 提示）")
                                else store.pushRoute(route)
                            }.padding(horizontal = 16.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            AvatarDisc(icon.take(1), RefColors.peachSoft, 34.dp)
                            Spacer(Modifier.width(12.dp))
                            Txt(label, RefType.s14, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                            Txt("›", RefType.s18, RefColors.textSecondary)
                        }
                    }
                    DashedDivider()
                    Row(
                        modifier = Modifier.fillMaxWidth().height(64.dp).clickable { showLogout = true }.padding(horizontal = 16.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Txt("登出", RefType.s14, RefColors.danger, FontWeight.Medium, modifier = Modifier.weight(1f))
                        Txt("›", RefType.s18, RefColors.danger)
                    }
                }

                SectionCard {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        SecondaryButton("孩子檔案", { store.pushRoute("/proto/me/children") }, Modifier.weight(1f))
                        SecondaryButton("切換角色", { store.pushRoute("/proto/hub") }, Modifier.weight(1f))
                    }
                }

                Box(
                    modifier = Modifier.fillMaxWidth().height(122.dp).clip(RefShapes.r24).background(meReportBrush)
                        .clickable { store.pushRoute("/proto/me/family-report") }.padding(20.dp)
                ) {
                    Row(Modifier.fillMaxSize(), verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Txt("我家庭嘅報告", RefType.s22, RefColors.surfaceCard, FontWeight.Bold)
                            Txt("用天賦，指引家庭的成長方向", RefType.s13, RefColors.surfaceCard)
                        }
                        Image(
                            painter = painterResource(drawableRes("me_report")),
                            contentDescription = null,
                            modifier = Modifier.size(90.dp),
                            contentScale = ContentScale.Fit
                        )
                    }
                }

                Column(
                    modifier = Modifier.fillMaxWidth().height(186.dp).clip(RefShapes.r24).background(meContactBrush).padding(20.dp),
                    verticalArrangement = Arrangement.SpaceBetween
                ) {
                    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.Top) {
                        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                            Txt("我們很在意你的想法", RefType.s20, RefColors.ink, FontWeight.Bold)
                            Txt("有任何建議或者遇到問題，都可以隨時搵我哋傾。", RefType.s13, RefColors.textSecondary)
                        }
                        Image(
                            painter = painterResource(drawableRes("me_contact")),
                            contentDescription = null,
                            modifier = Modifier.size(84.dp),
                            contentScale = ContentScale.Fit
                        )
                    }
                    Row {
                        Box(
                            modifier = Modifier.clip(RefShapes.pill).background(RefColors.whatsappGreen)
                                .clickable { store.pushRoute("/proto/me/contact") }.padding(horizontal = 22.dp, vertical = 10.dp)
                        ) { Txt("聯繫我們", RefType.s16, RefColors.surfaceCard, FontWeight.Bold) }
                    }
                }
                Spacer(Modifier.height(16.dp))
            }
        }
    }
}

@Composable
fun MeProfileScreen() {
    val store = LocalStore.current
    var editing by remember { mutableStateOf(false) }
    var tempName by remember { mutableStateOf(store.profileName.value) }
    AimeeeScaffold(title = "個人資料", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 24.dp) {
                AvatarDisc(store.profileName.value, RefColors.chipSelectedBg, 72.dp)
                Txt(store.profileName.value, RefType.s22, RefColors.ink, FontWeight.Bold)
                StatusBadge(store.userTier.value.uppercase(), RefColors.peachActionBg, RefColors.peachActionText)
                Txt(FakeData.user.learnerTagZh, RefType.s13, RefColors.textSecondary)
            }
            SectionCard {
                if (editing) {
                    Txt("修改顯示名稱", RefType.s14, RefColors.ink, FontWeight.Medium)
                    RefTextField(tempName, { tempName = it }, "顯示名稱")
                    AaPrimaryButton("儲存名稱", {
                        if (tempName.trim().isNotEmpty()) {
                            store.profileName.value = tempName.trim()
                            editing = false
                            store.showToast("已更新顯示名稱")
                        }
                    })
                } else {
                    SecondaryButton("編輯資料", { tempName = store.profileName.value; editing = true }, Modifier.fillMaxWidth())
                }
            }
        }
    }
}

@Composable
fun MeSettingsScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "設定", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("外觀", RefType.s16, RefColors.ink, FontWeight.Bold)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    PillChip("跟系統", !store.appearanceDark.value, { store.appearanceDark.value = false }, Modifier.weight(1f))
                    PillChip("淺色（示範）", store.appearanceDark.value, { store.appearanceDark.value = true }, Modifier.weight(1f))
                }
            }
            SectionCard(padding = 0.dp) {
                MenuLinkRow("通知設定", { store.pushRoute("/proto/me/settings/notifications") })
                LineDivider(inset = 16.dp)
                MenuLinkRow("私隱設定", { store.pushRoute("/proto/me/settings/privacy") })
                LineDivider(inset = 16.dp)
                MenuLinkRow("語言", { store.pushRoute("/proto/me/language") }, trailingText = if (store.lang.value == Lang.zhHK) "繁體中文" else "English")
                LineDivider(inset = 16.dp)
                MenuLinkRow("聯繫我們", { store.pushRoute("/proto/me/contact") })
                LineDivider(inset = 16.dp)
                MenuLinkRow("關於Aimeee", { store.pushRoute("/proto/me/about") })
            }
        }
    }
}

@Composable
fun MeNotifSettingsScreen() {
    val store = LocalStore.current
    val prefs = store.notifPrefs.value
    AimeeeScaffold(title = "通知設定", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard {
                prefs.forEach { (k, v) ->
                    SwitchRow(k, v, { checked -> store.notifPrefs.value = store.notifPrefs.value + (k to checked) },
                        if (k == "安靜時段") "22:00 – 08:00（安靜時段內不發送推送）" else "狀態會儲存在本地示範 store")
                    LineDivider()
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun MePrivacyScreen() {
    val store = LocalStore.current
    var confirmDelete by remember { mutableStateOf(false) }
    AimeeeScaffold(
        title = "私隱設定",
        onBack = { store.popRoute() },
        overlay = {
            if (confirmDelete) {
                CenterOverlay({ confirmDelete = false }) {
                    Txt("申請刪除帳戶資料？", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("呢個係本地示範流程，確認後只會更新頁面狀態為「處理中」。", RefType.s14, RefColors.textSecondary)
                    AaPrimaryButton("確認提交申請", {
                        store.deletePending.value = true
                        confirmDelete = false
                    }, solidColor = RefColors.danger)
                    SecondaryButton("取消", { confirmDelete = false }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("私隱偏好", RefType.s18, RefColors.ink, FontWeight.Bold)
                store.privacyToggles.value.forEach { (k, v) ->
                    SwitchRow(k, v, { c -> store.privacyToggles.value = store.privacyToggles.value + (k to c) })
                }
            }
            SectionCard {
                Txt("我的資料匯出", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("喺本機產生一份 JSON 預覽，絕不連接網絡。", RefType.s12, RefColors.textSecondary)
                SecondaryButton("匯出我的資料", {
                    store.lastExport.value = "{\"name\":\"${store.profileName.value}\",\"tier\":\"${store.userTier.value}\",\"childrenCount\":${store.childrenList.value.size},\"ordersCount\":${store.orders.value.size}}"
                    store.showToast("已生成本地資料預覽（示範）")
                }, Modifier.fillMaxWidth())
                store.lastExport.value?.let { json ->
                    Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.inputBg).padding(12.dp)) {
                        Txt(json, RefType.s12, RefColors.ink)
                    }
                }
            }
            SectionCard {
                Txt("刪除帳戶申請", RefType.s18, RefColors.ink, FontWeight.Bold)
                if (store.deletePending.value) {
                    StatusBadge("處理中（示範）", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                    SecondaryButton("撤回申請", { store.deletePending.value = false }, Modifier.fillMaxWidth())
                } else {
                    SecondaryButton("申請刪除帳戶", { confirmDelete = true }, Modifier.fillMaxWidth())
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun MeLanguageScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "語言", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row(Modifier.fillMaxWidth().clickable { store.lang.value = Lang.zhHK }.padding(vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                    Txt("繁體中文（香港）", RefType.s16, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                    if (store.lang.value == Lang.zhHK) Txt("✓", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                }
                LineDivider()
                Row(Modifier.fillMaxWidth().clickable { store.lang.value = Lang.en }.padding(vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                    Txt("English", RefType.s16, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                    if (store.lang.value == Lang.en) Txt("✓", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                }
            }
            AaPrimaryButton("確定", { store.popRoute() })
        }
    }
}

@Composable
fun MeFavoritesScreen() {
    val store = LocalStore.current
    var expiredDemo by remember { mutableStateOf(false) }
    AimeeeScaffold(title = "我的收藏", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                PillChip("全部", !expiredDemo, { expiredDemo = false }, Modifier.weight(1f))
                PillChip("已失效示例", expiredDemo, { expiredDemo = true }, Modifier.weight(1f))
            }
            val items = store.favoriteIds.value.mapNotNull { id ->
                FakeData.courses.firstOrNull { it.id == id }?.let { Triple(it.id, it.title, "課程・HK$${it.priceHkd}") }
                    ?: FakeData.activities.firstOrNull { it.id == id }?.let { Triple(it.id, it.title, "活動・HK$${it.priceHkd}") }
            }
            if (expiredDemo) {
                EmptyStateCard("1 個已失效收藏示例", "「聖誕特別音樂會」已圓滿結束，活動連結已失效。", "移除失效收藏", { store.showToast("已移除失效收藏（示範）") })
            } else if (items.isEmpty()) {
                EmptyStateCard("收藏夾係空嘅", "去課程詳情撳收藏就可以加返嚟呢度。")
            } else {
                items.forEach { (fid, title, sub) ->
                    SectionCard(onClick = {
                        if (FakeData.courses.any { it.id == fid }) store.pushRoute("/proto/courses/course/$fid") else store.pushRoute("/proto/play/$fid")
                    }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Txt(title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt(sub, RefType.s12, RefColors.textSecondary)
                            }
                            PillChip("移除", false, { store.favoriteIds.value = store.favoriteIds.value - fid })
                        }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun FamilyMembersScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "我的家庭成員", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AvatarDisc(store.profileName.value, RefColors.chipSelectedBg, 44.dp)
                    Spacer(Modifier.width(12.dp))
                    Txt(store.profileName.value, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                    StatusBadge("家長・管理員")
                }
            }
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AvatarDisc(FakeData.helper.initial, RefColors.lavenderSoft, 44.dp)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Txt(FakeData.helper.name, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("姐姐・照顧者", RefType.s12, RefColors.textSecondary)
                    }
                    StatusBadge("家庭幫手", RefColors.lavenderSoft, RefColors.scriptPurple)
                }
            }
            store.childrenList.value.filter { it.isHousehold }.forEach { c ->
                SectionCard(onClick = { store.pushRoute("/proto/me/children/${c.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        AvatarDisc(c.name, avatarTint(c.tint), 44.dp)
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt(c.name, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt(c.ageLabel, RefType.s12, RefColors.textSecondary)
                        }
                        StatusBadge("小朋友", RefColors.softMint, RefColors.successInk)
                    }
                }
            }
            AaPrimaryButton("＋ 邀請家人加入", { store.pushRoute("/proto/me/family/invite") })
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun FamilyInviteScreen() {
    val store = LocalStore.current
    var role by remember { mutableStateOf("伴侶") }
    var phone by remember { mutableStateOf("") }
    var linkGenerated by remember { mutableStateOf(false) }
    AimeeeScaffold(title = "邀請家人", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("邀請對象角色", RefType.s16, RefColors.ink, FontWeight.Bold)
                Row(Modifier.horizontalScrollCompat()) {
                    listOf("伴侶", "爺爺嫲嫲", "工人姐姐", "其他照顧者").forEach { r ->
                        PillChip(r, role == r, { role = r })
                        Spacer(Modifier.width(8.dp))
                    }
                }
                Txt("對方稱呼（選填）", RefType.s14, RefColors.ink)
                RefTextField(phone, { phone = it }, "輸入對方稱呼或電話（只作本地示範）")
            }
            AaPrimaryButton("產生邀請連結", { linkGenerated = true })
            if (linkGenerated) {
                SectionCard {
                    Txt("邀請連結已產生（假連結，不會發送）", RefType.s14, RefColors.ink, FontWeight.Bold)
                    Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.inputBg).padding(12.dp)) {
                        Txt("https://example.invalid/join/demo123", RefType.s13, RefColors.orangeInk)
                    }
                    SecondaryButton("複製邀請連結", { store.showToast("已複製假邀請連結（示範）") }, Modifier.fillMaxWidth())
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
private fun Modifier.horizontalScrollCompat(): Modifier = this.horizontalScroll(rememberScrollState())

@Composable
fun FriendInviteScreen() {
    val store = LocalStore.current
    var copied by remember { mutableStateOf(false) }
    AimeeeScaffold(title = "邀請好友", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Column(Modifier.fillMaxWidth().clip(RefShapes.r24).background(peachBandBrush).padding(24.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Txt("邀請好友齊齊賺米星", RefType.s22, RefColors.surfaceCard, FontWeight.Bold)
                Txt("好友註冊後，你同好友都會獲得 100 米星獎賞（本地示範，不會發放真獎勵）。", RefType.s14, RefColors.surfaceCard)
            }
            SectionCard(horizontalAlignment = Alignment.CenterHorizontally) {
                Txt("你的專屬邀請碼", RefType.s14, RefColors.textSecondary)
                Txt("DEMO88", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                if (copied) StatusBadge("✓ 已複製邀請碼")
            }
            AaPrimaryButton("複製邀請碼", { copied = true; store.showToast("已複製邀請碼 DEMO88") })
            SecondaryButton("查看邀請紀錄 ›", { store.pushRoute("/proto/invite/records") }, Modifier.fillMaxWidth())
        }
    }
}

@Composable
fun InviteRecordsScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "邀請紀錄", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            listOf("陳**・已註冊（+100 米星）" to "2026/12/20", "李**・已註冊（+100 米星）" to "2026/12/28", "黃**・邀請已發送" to "2027/01/01").forEach { (t, d) ->
                SectionCard {
                    Row { Txt(t, RefType.s14, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f)); Txt(d, RefType.s12, RefColors.textSecondary) }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun DocumentsScreen() {
    val store = LocalStore.current
    var cat by remember { mutableStateOf("全部") }
    var sheet by remember { mutableStateOf(false) }
    var newDoc by remember { mutableStateOf("") }
    val cats = listOf("全部") + store.documents.value.map { it.category }.distinct()
    val list = store.documents.value.filter { cat == "全部" || it.category == cat }

    AimeeeScaffold(
        title = "我的文件",
        onBack = { store.popRoute() },
        overlay = {
            if (sheet) {
                SheetOverlay({ sheet = false }) {
                    Txt("新增文件", RefType.s20, RefColors.ink, FontWeight.Bold)
                    RefTextField(newDoc, { newDoc = it }, "文件名稱（例：出生證明副本）")
                    AaPrimaryButton("儲存文件記錄", {
                        if (newDoc.trim().isNotEmpty()) {
                            store.documents.value = store.documents.value + com.aimeee.refui.data.DocumentsItem(store.nextId("doc"), newDoc.trim(), "自訂", "2027/01/01")
                            newDoc = ""
                            sheet = false
                            store.showToast("已加入文件列表（示範）")
                        }
                    }, enabled = newDoc.trim().isNotEmpty())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(modifier = Modifier.horizontalScrollCompat(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                cats.forEach { c -> PillChip(c, cat == c, { cat = c }) }
            }
            SecondaryButton("＋ 新增文件", { sheet = true }, Modifier.fillMaxWidth())
            list.forEach { d ->
                SectionCard {
                    Row {
                        Column(Modifier.weight(1f)) {
                            Txt(d.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt("更新日期：${d.updatedLabel}", RefType.s12, RefColors.textSecondary)
                        }
                        StatusBadge(d.category)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun ChildrenListScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "孩子檔案", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            store.childrenList.value.forEach { c ->
                SectionCard(onClick = { store.pushRoute("/proto/me/children/${c.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        AvatarDisc(c.name, avatarTint(c.tint), 48.dp)
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt(c.name, RefType.s18, RefColors.ink, FontWeight.Bold)
                            Txt(c.ageLabel, RefType.s13, RefColors.textSecondary)
                            Spacer(Modifier.height(4.dp))
                            StatusBadge(c.stageLabel, RefColors.lavenderSoft, RefColors.scriptPurple)
                        }
                        StatusBadge(if (c.isHousehold) "家庭成員" else "非家庭成員", if (c.isHousehold) RefColors.softMint else RefColors.warningBg, if (c.isHousehold) RefColors.successInk else RefColors.warningText)
                    }
                }
            }
            SectionCard(onClick = { store.pushRoute("/proto/me/child") }, bg = RefColors.peachSoft, borderColor = RefColors.chipSelectedBorder, horizontalAlignment = Alignment.CenterHorizontally, padding = 20.dp) {
                Txt("＋ 添加孩子資料", RefType.s16, RefColors.orangeInk, FontWeight.Bold)
                Txt("建立檔案後可以記錄興趣同報名活動", RefType.s12, RefColors.textSecondary)
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun ChildFormScreen(queryChildId: String?) {
    val store = LocalStore.current
    val existing = queryChildId?.let { id -> store.childrenList.value.firstOrNull { it.id == id } }
    var name by remember { mutableStateOf(existing?.name ?: "") }
    var dob by remember { mutableStateOf(existing?.dobLabel ?: "2023-05-20") }
    var gender by remember { mutableStateOf(existing?.gender ?: "男仔") }
    var stage by remember { mutableStateOf(existing?.stageLabel ?: "幼稚園 K3") }

    AimeeeScaffold(title = if (existing != null) "編輯孩子資料" else "添加孩子", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("孩子姓名或暱稱", RefType.s14, RefColors.ink, FontWeight.Medium)
                RefTextField(name, { name = it }, "例：小樂")
                Txt("出生日期（假日期選擇）", RefType.s14, RefColors.ink, FontWeight.Medium)
                Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    listOf("2023-05-20", "2022-09-15", "2025-11-02").forEach { d ->
                        PillChip(d, dob == d, { dob = d }, Modifier.weight(1f), height = 34.dp)
                    }
                }
            }
            SectionCard {
                Txt("性別", RefType.s14, RefColors.ink, FontWeight.Medium)
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    listOf("男仔" to RefColors.skySoft, "女仔" to RefColors.lavenderSoft).forEach { (g, tint) ->
                        val sel = gender == g
                        Column(
                            modifier = Modifier.weight(1f).clip(RefShapes.r16).background(tint)
                                .border(2.dp, if (sel) RefColors.chipSelectedBorder else RefColors.surfaceCard, RefShapes.r16)
                                .clickable { gender = g }.padding(14.dp),
                            horizontalAlignment = Alignment.CenterHorizontally
                        ) {
                            Txt(if (sel) "✓ $g" else g, RefType.s14, RefColors.ink, FontWeight.Medium)
                        }
                    }
                }
            }
            SectionCard {
                Txt("就讀階段", RefType.s14, RefColors.ink, FontWeight.Medium)
                Row(Modifier.horizontalScrollCompat(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("嬰兒", "幼兒班 PN", "幼稚園 K3", "小學").forEach { s ->
                        PillChip(s, stage == s, { stage = s })
                    }
                }
            }
            AaPrimaryButton("儲存孩子檔案", {
                if (name.trim().isEmpty()) {
                    store.showToast("請先填寫孩子名字")
                } else {
                    if (existing != null) {
                        store.childrenList.value = store.childrenList.value.map {
                            if (it.id == existing.id) it.copy(name = name.trim(), dobLabel = dob, gender = gender, stageLabel = stage) else it
                        }
                    } else {
                        store.addChild(name, dob, gender, stage)
                    }
                    store.navigateRoot("/proto/me/children")
                }
            })
        }
    }
}

@Composable
fun ChildDetailScreen(id: String, tabParam: String?) {
    val store = LocalStore.current
    val child = store.childrenList.value.firstOrNull { it.id == id } ?: store.childrenList.value.first()
    val initialTab = when (tabParam) {
        "activities", "act" -> 1
        "certificates", "cert" -> 2
        else -> 0
    }
    var tab by remember(child.id, tabParam) { mutableStateOf(initialTab) }

    AimeeeScaffold(title = "孩子檔案詳情", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    AvatarDisc(child.name, avatarTint(child.tint), 56.dp)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Txt(child.name, RefType.s22, RefColors.ink, FontWeight.Bold)
                        Txt(child.ageLabel, RefType.s13, RefColors.textSecondary)
                    }
                    StatusBadge("資料完整", RefColors.softMint, RefColors.successInk)
                }
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    SecondaryButton("編輯資料", { store.pushRoute("/proto/me/child?child=${child.id}") }, Modifier.weight(1f), height = 36.dp)
                }
            }
            SegmentedPills(listOf("基本資料", "報名活動", "證書記錄"), tab, { tab = it })
            when (tab) {
                0 -> SectionCard {
                    listOf("姓名" to child.name, "出生日期" to child.dobLabel, "性別" to child.gender, "階段" to child.stageLabel, "檔案編號" to child.id).forEach { (k, v) ->
                        Row(Modifier.fillMaxWidth().padding(vertical = 4.dp)) {
                            Txt(k, RefType.s14, RefColors.textSecondary, modifier = Modifier.width(90.dp))
                            Txt(v, RefType.s14, RefColors.ink, FontWeight.Medium)
                        }
                    }
                }
                1 -> {
                    store.orders.value.take(3).forEach { o ->
                        SectionCard(onClick = { store.pushRoute("/proto/matches/orders/${o.id}") }) {
                            Txt(o.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt("參賽小朋友：${child.name}・HK$${o.amountHkd}", RefType.s12, RefColors.textSecondary)
                        }
                    }
                    SecondaryButton("＋ 幫 ${child.name} 報名體驗活動（示範新增）", {
                        store.createFakeOrder("兒童探索體驗日（${child.name}）", 1, 120, "Aimeee 中心")
                        store.showToast("已新增一筆 ${child.name} 嘅報名記錄")
                    }, Modifier.fillMaxWidth())
                }
                else -> {
                    store.certificates.value.forEach { c ->
                        SectionCard(onClick = { store.pushRoute("/proto/matches/mine/certs/${c.id}") }) {
                            Row {
                                Txt(c.title, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                                StatusBadge(if (c.claimState == "claimed") "已領取" else "待領取")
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
fun FamilyReportScreen() {
    val store = LocalStore.current
    var generated by remember { mutableStateOf(false) }
    var generating by remember { mutableStateOf(false) }
    AimeeeScaffold(title = "我家庭嘅報告", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            if (!generated) {
                SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 28.dp) {
                    Txt("未有測試結果", RefType.s22, RefColors.ink, FontWeight.Bold)
                    Txt("完成簡單親子觀察問題後，就可以生成一份屬於你哋家庭嘅優勢觀察報告（示範，唔涉及任何定類標籤）。", RefType.s14, RefColors.textSecondary)
                    AaPrimaryButton(if (generating) "正在整理觀察結果…" else "創建專屬天賦報告", {
                        generating = true
                        generated = true
                        generating = false
                    })
                }
            } else {
                SectionCard {
                    Txt("家庭優勢觀察報告（示範）", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("以正面觀察角度記錄小朋友嘅興趣同優勢，唔會用定型標籤定義小朋友。", RefType.s12, RefColors.textSecondary)
                }
                listOf("探索力與好奇心" to 0.86f, "表達與創造力" to 0.74f, "社交同理心" to 0.68f).forEach { (title, v) ->
                    SectionCard {
                        Row { Txt(title, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f)); Txt("${(v * 100).toInt()}%", RefType.s14, RefColors.orangeInk, FontWeight.Bold) }
                        Box(Modifier.fillMaxWidth().height(10.dp).clip(RefShapes.pill).background(RefColors.peachSoft)) {
                            Box(Modifier.fillMaxWidth(v).fillMaxHeight().background(aaCtaBrush))
                        }
                    }
                }
                SecondaryButton("返回空狀態預覽", { generated = false }, Modifier.fillMaxWidth())
            }
        }
    }
}

@Composable
fun ContactScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "聯繫我們", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("我們很在意你的想法", RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt("我哋嘅客服團隊喺星期一至五 10:00–18:00 為你服務（示範文字）。", RefType.s14, RefColors.textSecondary)
            }
            AaPrimaryButton("WhatsApp 聯繫我們（示範）", { store.showToast("示範：將開啟 WhatsApp") }, solidColor = RefColors.whatsappGreen)
            SecondaryButton("電郵：hello@example.invalid", { store.showToast("示範電郵地址，不會開啟郵件客戶端") }, Modifier.fillMaxWidth())
        }
    }
}

@Composable
fun AboutScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "關於Aimeee", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 28.dp) {
                Txt("Aimeee", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                Txt("參考介面原型（Jetpack Compose）", RefType.s14, RefColors.ink)
                Txt("版本 1.0.0・全部資料為本地假資料，不連接任何伺服器。", RefType.s12, RefColors.textSecondary)
            }
            SectionCard {
                Txt("設計說明", RefType.s16, RefColors.ink, FontWeight.Bold)
                Txt("呢個 build 用嚟展示畫面流程、金標 chrome 同互動狀態。所有金額、訂單同 AI 回覆都係示範用途。", RefType.s13, RefColors.textSecondary)
            }
        }
    }
}

@Composable
fun AccountAreaScreen() {
    val store = LocalStore.current
    var s1 by remember(store.familyCompletion.value) { mutableStateOf(store.familyCompletion.value >= 74) }
    var s2 by remember(store.familyCompletion.value) { mutableStateOf(store.familyCompletion.value >= 88) }
    var s3 by remember(store.familyCompletion.value) { mutableStateOf(store.familyCompletion.value >= 100) }
    fun recompute(a: Boolean, b: Boolean, c: Boolean) {
        store.familyCompletion.value = 60 + (if (a) 14 else 0) + (if (b) 14 else 0) + (if (c) 12 else 0)
    }

    AimeeeScaffold(title = "補充家庭信息", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Row { Txt("家庭信息完成度", RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f)); Txt("${store.familyCompletion.value}%", RefType.s18, RefColors.orangeInk, FontWeight.Bold) }
                Box(Modifier.fillMaxWidth().height(8.dp).clip(RefShapes.pill).background(RefColors.peachSoft)) {
                    Box(Modifier.fillMaxWidth(store.familyCompletion.value / 100f).fillMaxHeight().background(aaCtaBrush))
                }
            }
            SectionCard {
                SwitchRow("已填寫屋企地區（中西區）", s1, { s1 = it; recompute(it, s2, s3) })
                LineDivider()
                SwitchRow("已填寫小朋友興趣標籤", s2, { s2 = it; recompute(s1, it, s3) })
                LineDivider()
                SwitchRow("已填寫緊急聯絡人稱呼", s3, { s3 = it; recompute(s1, s2, it) })
            }
            AaPrimaryButton("完成並返回我的頁", { store.navigateRoot("/proto/me") })
        }
    }
}

@Composable
fun PartnerScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "合作與夥伴", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("合作入駐與夥伴計劃", RefType.s20, RefColors.ink, FontWeight.Bold)
                Txt("歡迎教育機構、親子商戶同非牟利團體聯絡我哋商討合作（示範頁面）。", RefType.s14, RefColors.textSecondary)
            }
            AaPrimaryButton("提交合作查詢（示範）", { store.showToast("已記錄合作查詢意向（本地示範）") })
        }
    }
}
