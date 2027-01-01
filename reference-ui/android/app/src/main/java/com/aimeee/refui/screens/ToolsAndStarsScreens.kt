package com.aimeee.refui.screens

import androidx.compose.foundation.Image
import androidx.compose.foundation.clickable
import androidx.compose.foundation.background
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
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.state.RedeemResult
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun StarsWalletScreen() {
    val store = LocalStore.current
    AimeeeScaffold(
        title = "我的米星",
        onBack = { store.popRoute() },
        trailing = {
            Box(Modifier.clip(RefShapes.pill).background(RefColors.peachActionBg).clickableNoRipple { store.pushRoute("/proto/stars/records") }.padding(horizontal = 12.dp, vertical = 6.dp)) {
                Txt("米星明細 ›", RefType.s12, RefColors.peachActionText, FontWeight.Bold)
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Box(Modifier.fillMaxWidth().height(116.dp).clip(RefShapes.r24).background(peachBandBrush).padding(20.dp)) {
                Column {
                    Txt("Aimeee 米星錢包", RefType.s20, RefColors.surfaceCard, FontWeight.Bold)
                    Txt("儲米星・換禮物・親子一齊玩", RefType.s13, RefColors.surfaceCard)
                }
            }
            SectionCard(modifier = Modifier.fillMaxWidth().height(136.dp), bg = RefColors.surfaceCard, borderColor = RefColors.hairlineCool, padding = 20.dp) {
                Row(Modifier.fillMaxHeight(), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("目前米星餘額", RefType.s13, RefColors.textSecondary)
                        Txt(if (store.starBalanceNullDemo.value) "未開始" else "${store.starBalance.value}", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                    }
                    Txt("米星", RefType.s16, RefColors.textSecondary)
                }
            }
            SwitchRow("模擬未開通(null)餘額", store.starBalanceNullDemo.value, { store.starBalanceNullDemo.value = it }, "開啟後餘額卡會顯示「未開始」狀態")

            AaPrimaryButton(if (store.starCheckedIn.value) "今日已簽到 ✓" else "簽到領米星（+10）", {
                if (store.checkInStars()) store.showToast("簽到成功！米星 +10") else store.showToast("今日已經簽到咗啦")
            }, enabled = !store.starCheckedIn.value)

            Row(verticalAlignment = Alignment.CenterVertically) {
                Txt("米星商城", RefType.s20, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                Txt("進入米星商城 ›", RefType.s13, RefColors.orangeInk, modifier = Modifier.clickableNoRipple { store.pushRoute("/proto/stars/shop") })
            }
            FakeData.starProducts.take(6).chunked(2).forEach { rowItems ->
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    rowItems.forEach { p ->
                        SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/stars/shop/${p.id}") }) {
                            StatusBadge(p.tag, RefColors.peachSoft, RefColors.peachActionText)
                            Txt(p.title, RefType.s16, RefColors.ink, FontWeight.Bold, maxLines = 2)
                            Txt("${p.costStars} 米星", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                        }
                    }
                    if (rowItems.size == 1) Spacer(Modifier.weight(1f))
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}

private fun Modifier.clickableNoRipple(onClick: () -> Unit): Modifier =
    this.clickable(onClick = onClick)

@Composable
fun StarRecordsScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "米星明細", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            SectionCard(bg = RefColors.peachSoft, borderColor = null) {
                Txt("目前餘額：${store.starBalance.value} 米星", RefType.s16, RefColors.orangeInk, FontWeight.Bold)
            }
            store.starLedger.value.forEach { l ->
                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Txt(l.title, RefType.s16, RefColors.ink, FontWeight.Medium)
                            Txt(l.dateLabel, RefType.s12, RefColors.textSecondary)
                        }
                        Txt(if (l.delta >= 0) "+${l.delta}" else "${l.delta}", RefType.s20, if (l.delta >= 0) RefColors.successInk else RefColors.orangeInk, FontWeight.Bold)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun StarShopScreen() {
    val store = LocalStore.current
    var filter by remember { mutableStateOf(0) }
    val products = when (filter) {
        1 -> FakeData.starProducts.filter { it.stockStatus == "available" }
        2 -> FakeData.starProducts.filter { it.stockStatus != "available" }
        else -> FakeData.starProducts
    }
    AimeeeScaffold(title = "米星商城", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf("全部", "可用", "狀態示範").forEachIndexed { i, l -> PillChip(l, filter == i, { filter = i }, Modifier.weight(1f)) }
            }
            products.chunked(2).forEach { pair ->
                Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                    pair.forEach { p ->
                        SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/stars/shop/${p.id}") }) {
                            StatusBadge(p.tag, if (p.stockStatus == "available") RefColors.peachSoft else RefColors.inputBg, if (p.stockStatus == "available") RefColors.peachActionText else RefColors.textSecondary)
                            Txt(p.title, RefType.s16, RefColors.ink, FontWeight.Bold, maxLines = 2)
                            Txt("${p.costStars} 米星", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                        }
                    }
                    if (pair.size == 1) Spacer(Modifier.weight(1f))
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun StarProductDetailScreen(id: String, queryProduct: String?) {
    val store = LocalStore.current
    val pid = queryProduct ?: id
    val p = FakeData.starProducts.firstOrNull { it.id == pid } ?: FakeData.starProducts.first()
    var status by remember(p.id) { mutableStateOf(p.stockStatus) }
    var confirmSheet by remember { mutableStateOf(false) }
    var successMsg by remember(p.id) { mutableStateOf<String?>(null) }
    var insufficientNote by remember(p.id) { mutableStateOf(false) }

    val reasonLabel = when (status) {
        "available" -> "立即兌換"
        "delisted" -> "已下架"
        "limit-reached" -> "已達限兌次數"
        "insufficient-stars" -> "米星不足"
        else -> "已售罄（缺貨）"
    }

    AimeeeScaffold(
        title = "商品詳情",
        onBack = { store.popRoute() },
        overlay = {
            if (confirmSheet) {
                SheetOverlay({ confirmSheet = false }) {
                    Txt("確認以 ${p.costStars} 米星兌換？", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt(p.title, RefType.s16, RefColors.ink)
                    Txt("目前餘額：${store.starBalance.value} 米星・兌換後餘額：${store.starBalance.value - p.costStars} 米星", RefType.s13, RefColors.textSecondary)
                    AaPrimaryButton("確認兌換", {
                        when (store.redeemStarProduct(p.id)) {
                            RedeemResult.SUCCESS -> {
                                confirmSheet = false
                                insufficientNote = false
                                successMsg = "成功兌換「${p.title}」！扣除 ${p.costStars} 米星，餘額仲有 ${store.starBalance.value} 米星。"
                                store.showToast("兌換成功！")
                            }
                            RedeemResult.INSUFFICIENT -> {
                                confirmSheet = false
                                insufficientNote = true
                            }
                            RedeemResult.UNAVAILABLE -> {
                                confirmSheet = false
                                store.showToast("此商品目前唔可以兌換")
                            }
                        }
                    })
                    SecondaryButton("再諗吓", { confirmSheet = false }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("狀態預覽（切換 stockStatus）", RefType.s12, RefColors.textSecondary)
                Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("available" to "可兌換", "delisted" to "已下架", "limit-reached" to "達上限", "insufficient-stars" to "米星不足", "out-of-stock" to "缺貨").forEach { (k, l) ->
                        PillChip(l, status == k, { status = k; insufficientNote = false; successMsg = null })
                    }
                }
            }
            SectionCard(padding = 24.dp, horizontalAlignment = Alignment.CenterHorizontally) {
                Box(Modifier.size(120.dp).clip(RefShapes.r24).background(RefColors.peachSoft), contentAlignment = Alignment.Center) {
                    Txt("★", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                }
                StatusBadge(p.tag)
                Txt(p.title, RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt("${p.costStars} 米星", RefType.s30, RefColors.orangeInk, FontWeight.Bold)
                Txt("你的米星餘額：${store.starBalance.value}", RefType.s14, RefColors.textSecondary)
            }
            if (successMsg != null) {
                SectionCard(bg = RefColors.successSoft, borderColor = null) {
                    Txt("✓ $successMsg", RefType.s14, RefColors.successInk, FontWeight.Medium)
                }
            }
            if (insufficientNote || (status == "available" && store.starBalance.value < p.costStars && insufficientNote)) {
                SectionCard(bg = RefColors.warningBg, borderColor = null) {
                    Txt("米星不足：需要 ${p.costStars} 米星，你而家有 ${store.starBalance.value} 米星。可以去簽到或做任務儲米星！", RefType.s14, RefColors.warningText)
                }
            }
            if (status == "available") {
                AaPrimaryButton("立即兌換", { confirmSheet = true })
            } else {
                AaPrimaryButton(reasonLabel, {}, enabled = false)
                Txt("原因：$reasonLabel", RefType.s13, RefColors.textSecondary)
            }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                SecondaryButton("返回商城", { store.pushRoute("/proto/stars/shop") }, Modifier.weight(1f))
                SecondaryButton("去賺米星", { store.pushRoute("/proto/stars") }, Modifier.weight(1f))
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun AiToolsHubScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "AI 工具", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
            Box(Modifier.fillMaxWidth().clip(RefShapes.r32).background(peachBandBrush).padding(24.dp)) {
                Column {
                    Txt("親子 AI 工具箱", RefType.s28, RefColors.surfaceCard, FontWeight.Bold)
                    Txt("培養小朋友理財觀念同好習慣", RefType.s14, RefColors.surfaceCard)
                }
            }
            SectionCard(radiusShape = RefShapes.r32, padding = 20.dp, onClick = { store.pushRoute("/proto/ai-tools/rewards") }) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("獎勵", RefType.s22, RefColors.ink, FontWeight.Bold)
                        Txt("小朋友任務星星與禮物兌換", RefType.s14, RefColors.textSecondary)
                        Spacer(Modifier.height(10.dp))
                        StatusBadge("立即進入 ›", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                    }
                    Image(painterResource(drawableRes("reward_card_art")), null, Modifier.size(104.dp), contentScale = ContentScale.Fit)
                }
            }
            SectionCard(radiusShape = RefShapes.r32, padding = 20.dp, onClick = { store.pushRoute("/proto/ai-tools/bank") }) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("模擬小銀行", RefType.s22, RefColors.ink, FontWeight.Bold)
                        Txt("零用錢記帳本與儲蓄小目標", RefType.s14, RefColors.textSecondary)
                        Spacer(Modifier.height(10.dp))
                        StatusBadge("立即進入 ›", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                    }
                    Image(painterResource(drawableRes("bank_card_art")), null, Modifier.size(104.dp), contentScale = ContentScale.Fit)
                }
            }
        }
    }
}

@Composable
fun RewardsScreen() {
    val store = LocalStore.current
    var childId by remember { mutableStateOf("c1") }
    var tab by remember { mutableStateOf(0) }
    var addSheet by remember { mutableStateOf(false) }
    var giftTarget by remember { mutableStateOf<com.aimeee.refui.data.RewardgiftsItem?>(null) }
    var newTaskTitle by remember { mutableStateOf("") }
    var newTaskStars by remember { mutableStateOf(3) }
    var lastExchanged by remember { mutableStateOf<String?>(null) }

    val stars = store.rewardBalances.value[childId] ?: 0
    val tasks = store.rewardTasks.value.filter { it.childId == childId }

    AimeeeScaffold(
        title = "獎勵",
        onBack = { store.popRoute() },
        overlay = {
            if (addSheet) {
                SheetOverlay({ addSheet = false }) {
                    Txt("新增獎勵任務", RefType.s20, RefColors.ink, FontWeight.Bold)
                    RefTextField(newTaskTitle, { newTaskTitle = it }, "例：自己收好玩具")
                    Txt("完成可獲星星：$newTaskStars 粒", RefType.s14, RefColors.ink, FontWeight.Medium)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf(1, 2, 3, 5).forEach { n -> PillChip("$n 粒", newTaskStars == n, { newTaskStars = n }, Modifier.weight(1f)) }
                    }
                    AaPrimaryButton("新增任務", {
                        if (store.addRewardTask(childId, newTaskTitle, newTaskStars)) {
                            newTaskTitle = ""
                            addSheet = false
                            store.showToast("已新增任務")
                        }
                    })
                }
            }
            giftTarget?.let { gift ->
                SheetOverlay({ giftTarget = null }) {
                    Txt("用 ${gift.costStars} 粒獎勵星星換「${gift.title}」？", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("目前獎勵星星：$stars 粒・兌換後剩餘：${stars - gift.costStars} 粒", RefType.s14, RefColors.textSecondary)
                    AaPrimaryButton("確認兌換", {
                        if (store.redeemGift(childId, gift.id)) {
                            val rem = store.rewardBalances.value[childId] ?: 0
                            lastExchanged = "已兌換「${gift.title}」，仲有 $rem 粒獎勵星星"
                            giftTarget = null
                            store.showToast("兌換成功！")
                        } else {
                            giftTarget = null
                            store.showToast("星星唔夠，繼續儲啦！")
                        }
                    }, enabled = stars >= gift.costStars)
                    SecondaryButton("取消", { giftTarget = null }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                store.childrenList.value.take(4).forEach { c -> PillChip(c.name, childId == c.id, { childId = c.id }) }
            }
            SectionCard(bg = RefColors.lavenderSoft, borderColor = null, padding = 20.dp) {
                Txt("呢個小朋友嘅獎勵星星（獨立於米星錢包）", RefType.s12, RefColors.scriptPurple)
                Row(verticalAlignment = Alignment.Bottom) {
                    Txt("★ $stars", RefType.s34, RefColors.brandPurple, FontWeight.Bold)
                    Spacer(Modifier.width(8.dp))
                    Txt("粒獎勵星星", RefType.s14, RefColors.textSecondary)
                }
            }
            SegmentedPills(listOf("每日任務", "禮物兌換"), tab, { tab = it })
            if (lastExchanged != null) {
                SectionCard(bg = RefColors.successSoft, borderColor = null) {
                    Txt("✓ ${lastExchanged!!}", RefType.s14, RefColors.successInk, FontWeight.Bold)
                }
            }
            if (tab == 0) {
                SectionCard(bg = RefColors.peachSoft, borderColor = null) {
                    Txt("星星唔會因未完成任務而扣減，小朋友之間唔比較", RefType.s13, RefColors.peachActionText, FontWeight.Medium)
                }
                SecondaryButton("＋ 新增任務", { addSheet = true }, Modifier.fillMaxWidth())
                tasks.forEach { t ->
                    SectionCard {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Txt(t.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("完成獎勵：+${t.stars} 粒星星", RefType.s12, RefColors.orangeInk)
                            }
                            if (t.done) StatusBadge("已完成") else SecondaryButton("家長確認", { store.confirmRewardTask(t.id); store.showToast("已確認打卡，+${t.stars} 粒星星") }, height = 38.dp)
                        }
                    }
                }
                if (tasks.isEmpty()) EmptyStateCard("呢位小朋友暫時冇任務", "撳「新增任務」幫佢加一個小目標啦。")
            } else {
                Txt("禮物兌換會扣除呢位小朋友嘅獎勵星星", RefType.s12, RefColors.textSecondary)
                store.rewardGifts.value.forEach { g ->
                    SectionCard(onClick = { giftTarget = g }) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Column(Modifier.weight(1f)) {
                                Txt(g.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt("需要 ${g.costStars} 粒獎勵星星", RefType.s13, RefColors.orangeInk, FontWeight.Medium)
                            }
                            StatusBadge("去兌換 ›")
                        }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun BankScreen() {
    val store = LocalStore.current
    var childId by remember { mutableStateOf("c1") }
    var entryKind by remember { mutableStateOf<String?>(null) }
    var amountText by remember { mutableStateOf("20") }
    var reason by remember { mutableStateOf("零用錢") }
    var confirmed by remember { mutableStateOf(false) }

    val balance = store.bankBalance(childId)
    val goal = store.savingsGoalHkd
    val progress = (balance.toFloat() / goal).coerceIn(0f, 1f)

    AimeeeScaffold(
        title = "模擬小銀行",
        onBack = { store.popRoute() },
        overlay = {
            entryKind?.let { kind ->
                SheetOverlay({ entryKind = null }) {
                    Txt(if (kind == "in") "入錢記錄" else "使錢記錄", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("金額（港幣）", RefType.s14, RefColors.ink, FontWeight.Medium)
                    RefTextField(amountText, { amountText = it.filter { ch -> ch.isDigit() } }, "輸入金額", keyboardType = KeyboardType.Number)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        listOf("10", "20", "50", "100").forEach { a -> PillChip("\$$a", amountText == a, { amountText = a }, Modifier.weight(1f)) }
                    }
                    Txt("原因／類別", RefType.s14, RefColors.ink, FontWeight.Medium)
                    val reasons = if (kind == "in") listOf("零用錢", "利是", "幫手做家務") else listOf("買文具", "買零食", "買玩具")
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        reasons.forEach { r -> PillChip(r, reason == r, { reason = r }, Modifier.weight(1f)) }
                    }
                    Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.peachSoft).clickableNoRipple { confirmed = !confirmed }.padding(12.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Txt(if (confirmed) "✓" else "□", RefType.s20, RefColors.orangeInk, FontWeight.Bold)
                            Spacer(Modifier.width(10.dp))
                            Txt("家長已確認（必須勾選先可以記帳）", RefType.s14, RefColors.ink, FontWeight.Medium)
                        }
                    }
                    AaPrimaryButton("儲存記錄", {
                        val amt = amountText.toIntOrNull() ?: 0
                        if (store.addBankEntry(childId, kind, amt, reason, confirmed)) {
                            entryKind = null
                            confirmed = false
                            store.showToast("已新增記帳並更新結餘")
                        }
                    }, enabled = confirmed && (amountText.toIntOrNull() ?: 0) > 0)
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                store.childrenList.value.take(3).forEach { c -> PillChip(c.name, childId == c.id, { childId = c.id }) }
            }
            SectionCard(padding = 20.dp) {
                Txt("零用錢結餘（模擬）", RefType.s13, RefColors.textSecondary)
                Txt("HK\$$balance", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
            }
            SectionCard(bg = RefColors.savingsPeach, borderColor = null) {
                Txt("儲蓄目標：買單車", RefType.s16, RefColors.ink, FontWeight.Bold)
                Txt("目標 HK\$$goal・目前已儲進度 ${(progress * 100).toInt()}%", RefType.s12, RefColors.textSecondary)
                Box(Modifier.fillMaxWidth().height(10.dp).clip(RefShapes.pill).background(RefColors.surfaceCard)) {
                    Box(Modifier.fillMaxWidth(progress).fillMaxHeight().background(aaCtaBrush))
                }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                AaPrimaryButton("入錢", { entryKind = "in"; reason = "零用錢"; amountText = "20"; confirmed = false }, Modifier.weight(1f))
                SecondaryButton("使錢", { entryKind = "out"; reason = "買文具"; amountText = "10"; confirmed = false }, Modifier.weight(1f))
            }
            SectionTitle("記帳明細")
            store.bankEntries.value.filter { it.childId == childId }.forEach { b ->
                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Txt(b.note, RefType.s14, RefColors.ink, FontWeight.Medium)
                            Txt(b.dateLabel, RefType.s12, RefColors.textSecondary)
                        }
                        Txt(if (b.kind == "in") "+HK\$${b.amountHkd}" else "-HK\$${b.amountHkd}", RefType.s16, if (b.kind == "in") RefColors.successInk else RefColors.orangeInk, FontWeight.Bold)
                    }
                }
            }
            Txt("零用錢記帳本（示範），唔涉及真錢交易", RefType.s12, RefColors.textSecondary)
            Spacer(Modifier.height(12.dp))
        }
    }
}
