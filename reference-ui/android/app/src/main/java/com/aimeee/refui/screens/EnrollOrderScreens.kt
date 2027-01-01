package com.aimeee.refui.screens

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.clickable
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun EnrollScreen(hostKind: String, id: String, kindParam: String?, stepParam: String?) {
    val store = LocalStore.current
    val kind = kindParam ?: hostKind
    val title: String
    val venue: String
    val unitPrice: Int
    when (kind) {
        "course" -> {
            val c = FakeData.courses.firstOrNull { it.id == id } ?: FakeData.courses.first()
            title = c.title; venue = c.orgName; unitPrice = c.priceHkd
        }
        "match" -> {
            val m = FakeData.matches.firstOrNull { it.id == id } ?: FakeData.matches.first()
            title = m.title; venue = m.location; unitPrice = m.priceHkd
        }
        else -> {
            val a = FakeData.activities.firstOrNull { it.id == id } ?: FakeData.activities.first()
            title = a.title; venue = a.location; unitPrice = a.priceHkd
        }
    }

    val initialStep = when (stepParam) {
        "participants" -> 1
        "pay" -> 2
        "done" -> 3
        else -> 0
    }
    var step by remember(id, kind, stepParam) { mutableStateOf(initialStep) }
    var quantities by remember(id, kind) { mutableStateOf(mapOf("eo1" to 1, "eo2" to 0, "eo3" to 0)) }
    var selectedChildren by remember { mutableStateOf(setOf("c1")) }
    var extraParticipants by remember { mutableStateOf(listOf<String>()) }
    var payMethod by remember { mutableStateOf("信用卡 Visa **** 1234") }
    var sheet by remember { mutableStateOf<String?>(null) }
    var newName by remember { mutableStateOf("") }
    var createdOrderId by remember { mutableStateOf(store.lastCreatedOrderId.value.ifEmpty { store.orders.value.first().id }) }

    val totalItemsQty = quantities.values.sum()
    val totalHkd = FakeData.enrollOptions.sumOf { opt -> (quantities[opt.id] ?: 0) * opt.unitPriceHkd }

    AimeeeScaffold(
        title = when (step) { 0 -> "報名項目"; 1 -> "選擇參賽者"; 2 -> "付款"; else -> "支付成功" },
        onBack = { if (step in 1..2) step-- else store.popRoute() },
        ownFooter = {
            when (step) {
                0 -> AaPrimaryButton(if (totalItemsQty > 0) "下一步 · 合共 HK$${totalHkd}" else "請先選擇報名數量", { if (totalItemsQty > 0) step = 1 }, enabled = totalItemsQty > 0)
                1 -> Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    SecondaryButton("明細", { sheet = "breakdown" })
                    AaPrimaryButton("下一步（已選 ${selectedChildren.size} 位參賽者）", { step = 2 }, Modifier.weight(1f), enabled = selectedChildren.size > 0)
                }
                2 -> AaPrimaryButton("確認支付 · HK$${totalHkd}", {
                    createdOrderId = store.createFakeOrder(title, totalItemsQty, totalHkd, venue)
                    step = 3
                })
                else -> Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    SecondaryButton("返回首頁", { store.navigateRoot("/proto/home") })
                    AaPrimaryButton("查看訂單", { store.pushRoute("/proto/matches/orders/${createdOrderId}") }, Modifier.weight(1f))
                }
            }
        },
        overlay = {
            when (sheet) {
                "breakdown" -> SheetOverlay({ sheet = null }) {
                    Txt("收費明細", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt(title, RefType.s14, RefColors.textSecondary)
                    FakeData.enrollOptions.filter { (quantities[it.id] ?: 0) > 0 }.forEach { opt ->
                        Row(Modifier.fillMaxWidth()) {
                            Txt("${opt.label} × ${quantities[opt.id]}", RefType.s14, RefColors.ink, modifier = Modifier.weight(1f))
                            Txt("HK$${(quantities[opt.id] ?: 0) * opt.unitPriceHkd}", RefType.s14, RefColors.ink, FontWeight.Medium)
                        }
                    }
                    LineDivider()
                    Row(Modifier.fillMaxWidth()) {
                        Txt("總計", RefType.s16, RefColors.ink, FontWeight.Bold, Modifier.weight(1f))
                        Txt("HK$${totalHkd}", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                    }
                    AaPrimaryButton("關閉", { sheet = null })
                }
                "addPerson" -> SheetOverlay({ sheet = null }) {
                    Txt("新增參賽者", RefType.s20, RefColors.ink, FontWeight.Bold)
                    RefTextField(newName, { newName = it }, "輸入參賽者姓名（示範）")
                    AaPrimaryButton("加入參賽者名單", {
                        val n = newName.trim()
                        if (n.isNotEmpty()) {
                            extraParticipants = extraParticipants + n
                            newName = ""
                            sheet = null
                        }
                    }, enabled = newName.trim().isNotEmpty())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                val labels = listOf("1 選擇項目", "2 參賽者", "3 支付")
                labels.forEachIndexed { i, label ->
                    val active = step >= i || step == 3
                    Box(
                        modifier = Modifier.weight(1f).clip(RefShapes.r12)
                            .background(if (active) RefColors.peachActionBg else RefColors.surfaceCard)
                            .padding(vertical = 10.dp, horizontal = 6.dp),
                        contentAlignment = Alignment.Center
                    ) {
                        Txt(label, RefType.s12, if (active) RefColors.peachActionText else RefColors.textSecondary, FontWeight.Medium, maxLines = 1)
                    }
                }
            }

            SectionCard(bg = RefColors.peachSoft, borderColor = RefColors.hairline) {
                Txt(title, RefType.s16, RefColors.ink, FontWeight.Bold)
                Txt(venue, RefType.s12, RefColors.textSecondary)
                Txt("課程／活動單價參考：HK$${unitPrice}", RefType.s12, RefColors.accentText)
            }

            when (step) {
                0 -> {
                    SectionCard {
                        Txt("選擇票種與數量", RefType.s18, RefColors.ink, FontWeight.Bold)
                        FakeData.enrollOptions.forEach { opt ->
                            Row(Modifier.fillMaxWidth().padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                                Column(Modifier.weight(1f)) {
                                    Txt(opt.label, RefType.s14, RefColors.ink, FontWeight.Medium)
                                    Txt("HK$${opt.unitPriceHkd}", RefType.s13, RefColors.orangeInk, FontWeight.Bold)
                                }
                                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                                    Box(
                                        modifier = Modifier.size(32.dp).clip(CircleShape).background(RefColors.peachActionBg)
                                            .clickableStep { quantities = quantities + (opt.id to ((quantities[opt.id] ?: 0) - 1).coerceAtLeast(0)) },
                                        contentAlignment = Alignment.Center
                                    ) { Txt("−", RefType.s18, RefColors.peachActionText, FontWeight.Bold) }
                                    Txt("${quantities[opt.id] ?: 0}", RefType.s16, RefColors.ink, FontWeight.Bold)
                                    Box(
                                        modifier = Modifier.size(32.dp).clip(CircleShape).background(RefColors.chipSelectedBg)
                                            .clickableStep { quantities = quantities + (opt.id to ((quantities[opt.id] ?: 0) + 1)) },
                                        contentAlignment = Alignment.Center
                                    ) { Txt("＋", RefType.s16, RefColors.chipSelectedText, FontWeight.Bold) }
                                }
                            }
                            LineDivider()
                        }
                    }
                    Row(Modifier.fillMaxWidth()) {
                        Txt("目前合共", RefType.s14, RefColors.textSecondary, modifier = Modifier.weight(1f))
                        Txt("HK$${totalHkd}", RefType.s22, RefColors.orangeInk, FontWeight.Bold)
                    }
                }
                1 -> {
                    SectionCard {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Txt("已選 ${selectedChildren.size} 位參賽者", RefType.s16, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.weight(1f))
                        }
                        Txt("點擊小朋友卡選擇或取消參賽者（示範真實計數）", RefType.s12, RefColors.textSecondary)
                        store.childrenList.value.forEach { child ->
                            val sel = child.id in selectedChildren
                            Row(
                                modifier = Modifier.fillMaxWidth().clip(RefShapes.r16)
                                    .background(if (sel) RefColors.chipSelectedBg else RefColors.inputBg)
                                    .border(1.dp, if (sel) RefColors.chipSelectedBorder else RefColors.chipPlainBorder, RefShapes.r16)
                                    .clickableStep {
                                        selectedChildren = if (sel) selectedChildren - child.id else selectedChildren + child.id
                                    }
                                    .padding(12.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                AvatarDisc(child.name, RefColors.surfaceCard, 36.dp)
                                Spacer(Modifier.width(10.dp))
                                Column(Modifier.weight(1f)) {
                                    Txt(child.name, RefType.s14, RefColors.ink, FontWeight.Bold)
                                    Txt(child.ageLabel, RefType.s12, RefColors.textSecondary)
                                }
                                Txt(if (sel) "✓" else "", RefType.s18, RefColors.chipSelectedText, FontWeight.Bold)
                            }
                        }
                        extraParticipants.forEach { name ->
                            val sel = name in selectedChildren
                            Row(
                                modifier = Modifier.fillMaxWidth().clip(RefShapes.r16)
                                    .background(if (sel) RefColors.chipSelectedBg else RefColors.inputBg)
                                    .clickableStep { selectedChildren = if (sel) selectedChildren - name else selectedChildren + name }
                                    .padding(12.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Txt(name, RefType.s14, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                                Txt(if (sel) "✓" else "＋", RefType.s16, RefColors.chipSelectedText)
                            }
                        }
                        SecondaryButton("＋ 新增參賽者", { sheet = "addPerson" }, Modifier.fillMaxWidth())
                    }
                }
                2 -> {
                    SectionCard {
                        Txt("訂單摘要", RefType.s18, RefColors.ink, FontWeight.Bold)
                        Txt(title, RefType.s16, RefColors.ink, FontWeight.Medium)
                        Txt("票券總數：$totalItemsQty 張・參賽者：${selectedChildren.size} 位", RefType.s13, RefColors.textSecondary)
                        LineDivider()
                        Row(Modifier.fillMaxWidth()) {
                            Txt("應付金額", RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                            Txt("HK$${totalHkd}", RefType.s22, RefColors.orangeInk, FontWeight.Bold)
                        }
                    }
                    SectionCard {
                        Txt("付款方式（假資料）", RefType.s18, RefColors.ink, FontWeight.Bold)
                        listOf("信用卡 Visa **** 1234", "Apple Pay（示範）", "轉數快 FPS（示範）").forEach { pm ->
                            PillChip(if (payMethod == pm) "✓ $pm" else pm, payMethod == pm, { payMethod = pm }, Modifier.fillMaxWidth(), 42.dp)
                        }
                    }
                }
                else -> {
                    SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 24.dp) {
                        Box(Modifier.size(80.dp).clip(CircleShape).background(RefColors.successSoft), contentAlignment = Alignment.Center) {
                            Canvas(Modifier.size(44.dp)) {
                                val p = Path().apply {
                                    moveTo(size.width * 0.22f, size.height * 0.52f)
                                    lineTo(size.width * 0.44f, size.height * 0.74f)
                                    lineTo(size.width * 0.80f, size.height * 0.28f)
                                }
                                drawPath(p, RefColors.successInk, style = Stroke(width = 4.dp.toPx(), cap = StrokeCap.Round))
                            }
                        }
                        Txt("支付成功", RefType.s28, RefColors.ink, FontWeight.Bold)
                        Txt("訂單已建立（本地假資料，不會真實扣款）", RefType.s13, RefColors.textSecondary)
                        Txt("訂單編號：$createdOrderId", RefType.s12, RefColors.accentText)
                    }
                    SectionCard {
                        Txt(title, RefType.s16, RefColors.ink, FontWeight.Bold)
                        Txt("金額：HK$${totalHkd}・地點：$venue", RefType.s13, RefColors.textSecondary)
                        Txt("已選參賽者：${selectedChildren.size} 位", RefType.s13, RefColors.textSecondary)
                    }
                    SecondaryButton("查看我的比賽和活動", { store.pushRoute("/proto/matches/mine") }, Modifier.fillMaxWidth())
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

private fun Modifier.clickableStep(onClick: () -> Unit): Modifier =
    this.clickable(onClick = onClick)

@Composable
fun OrderDetailScreen(id: String) {
    val store = LocalStore.current
    val order = store.orders.value.firstOrNull { it.id == id } ?: store.orders.value.first()
    val effective = store.voucherPreview.value[order.id] ?: order.voucherState
    val label = when (effective) { "unused" -> "待使用"; "used" -> "已核銷"; else -> "已過期" }
    val badgeBg = when (effective) { "unused" -> RefColors.chipSelectedBg; "used" -> RefColors.successSoft; else -> RefColors.inputBg }
    val badgeInk = when (effective) { "unused" -> RefColors.chipSelectedText; "used" -> RefColors.successInk; else -> RefColors.textSecondary }

    AimeeeScaffold(title = "訂單票券", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt("狀態預覽（切換預覽不會修改真實訂單）", RefType.s12, RefColors.textSecondary)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("unused" to "待使用", "used" to "已核銷", "expired" to "已過期").forEach { (k, l) ->
                        PillChip(l, effective == k, {
                            store.voucherPreview.value = store.voucherPreview.value + (order.id to k)
                        }, Modifier.weight(1f))
                    }
                }
            }
            SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 24.dp) {
                StatusBadge(label, badgeBg, badgeInk)
                Spacer(Modifier.height(8.dp))
                Box(Modifier.size(196.dp), contentAlignment = Alignment.Center) {
                    QrCanvas(order.codeLast4 + order.id, active = effective == "unused")
                }
                Txt("示範 QR（僅供參考，無真實門票）", RefType.s12, RefColors.textSecondary)
                Txt("核銷碼：**** ${order.codeLast4}", RefType.s20, RefColors.ink, FontWeight.Bold)
                if (effective != "unused") {
                    StatusBadge(label, badgeBg, badgeInk)
                }
            }
            SectionCard {
                Txt("訂單資料", RefType.s18, RefColors.ink, FontWeight.Bold)
                val rows = listOf(
                    "訂單編號" to order.id,
                    "項目名稱" to order.title,
                    "使用日期" to order.dateLabel,
                    "地點" to order.venue,
                    "數量" to "${order.qty} 張",
                    "實付金額" to "HK$${order.amountHkd}"
                )
                rows.forEach { (k, v) ->
                    Row(Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
                        Txt(k, RefType.s13, RefColors.textSecondary, modifier = Modifier.width(88.dp))
                        Txt(v, RefType.s13, RefColors.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                    }
                }
            }
            SecondaryButton("聯絡客服", { store.showToast("示範：已聯絡客服（假資料）") }, Modifier.fillMaxWidth())
            SecondaryButton("返回我的比賽", { store.pushRoute("/proto/matches/mine") }, Modifier.fillMaxWidth())
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun MyMatchesScreen() {
    val store = LocalStore.current
    var tab by remember { mutableStateOf(0) }
    val tabs = listOf("全部", "待使用", "已完成", "已失效", "售後中")
    val filtered = when (tab) {
        1 -> store.orders.value.filter { it.voucherState == "unused" }
        2 -> store.orders.value.filter { it.voucherState == "used" }
        3 -> store.orders.value.filter { it.voucherState == "expired" }
        4 -> emptyList()
        else -> store.orders.value
    }

    AimeeeScaffold(title = "我的比賽和活動", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                tabs.forEachIndexed { i, label ->
                    Box(
                        modifier = Modifier.weight(1f).clip(RefShapes.r12)
                            .background(if (tab == i) RefColors.chipSelectedBg else RefColors.surfaceCard)
                            .clickableStep { tab = i }.padding(vertical = 10.dp, horizontal = 2.dp),
                        contentAlignment = Alignment.Center
                    ) { Txt(label, RefType.s12, if (tab == i) RefColors.chipSelectedText else RefColors.textSecondary, FontWeight.Medium, maxLines = 1) }
                }
            }
            if (filtered.isEmpty()) {
                EmptyStateCard("呢個分頁暫時冇訂單", if (tab == 4) "目前冇退款或售後申請中的訂單。" else "去活動或比賽頁面報名，訂單就會喺呢度出現。")
            }
            filtered.forEach { o ->
                val (lbl, bg, ink) = when (o.voucherState) {
                    "unused" -> Triple("待使用", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                    "used" -> Triple("已完成", RefColors.successSoft, RefColors.successInk)
                    else -> Triple("已失效", RefColors.inputBg, RefColors.textSecondary)
                }
                SectionCard(onClick = { store.pushRoute("/proto/matches/orders/${o.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Txt(o.title, RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                        StatusBadge(lbl, bg, ink)
                    }
                    Txt("${o.dateLabel}・${o.venue}", RefType.s12, RefColors.textSecondary)
                    Row { Txt("HK$${o.amountHkd}・${o.qty}張", RefType.s13, RefColors.orangeInk, FontWeight.Medium); Spacer(Modifier.weight(1f)); Txt("查看票券 ›", RefType.s12, RefColors.orangeInk) }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun CertsListScreen() {
    val store = LocalStore.current
    AimeeeScaffold(title = "證書記錄", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            store.certificates.value.forEach { c ->
                val claimed = c.claimState == "claimed"
                SectionCard(onClick = { store.pushRoute("/proto/matches/mine/certs/${c.id}") }) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Box(Modifier.size(44.dp).clip(CircleShape).background(RefColors.statusPlanned.soft), contentAlignment = Alignment.Center) {
                            Txt("★", RefType.s22, RefColors.statusPlanned.ring, FontWeight.Bold)
                        }
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt(c.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt("${c.tierLabel}・${c.dateLabel}", RefType.s12, RefColors.textSecondary)
                        }
                        StatusBadge(if (claimed) "已領取" else "待領取", if (claimed) RefColors.successSoft else RefColors.chipSelectedBg, if (claimed) RefColors.successInk else RefColors.chipSelectedText)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun CertDetailScreen(id: String) {
    val store = LocalStore.current
    val cert = store.certificates.value.firstOrNull { it.id == id } ?: store.certificates.value.first()
    val claimed = cert.claimState == "claimed"

    AimeeeScaffold(title = "證書詳情", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
            Column(
                modifier = Modifier.fillMaxWidth().clip(RefShapes.r24).background(RefColors.peachSoft)
                    .border(2.dp, RefColors.statusPlanned.ring, RefShapes.r24).padding(24.dp),
                verticalArrangement = Arrangement.spacedBy(10.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Txt("AIMEEE 成長紀念證書", RefType.s12, RefColors.orangeInk, FontWeight.Bold)
                Box(Modifier.size(64.dp).clip(CircleShape).background(RefColors.statusPlanned.soft), contentAlignment = Alignment.Center) {
                    Txt("★", RefType.s30, RefColors.statusPlanned.ring, FontWeight.Bold)
                }
                Txt(cert.title, RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt(cert.tierLabel, RefType.s16, RefColors.orangeInk, FontWeight.Medium)
                Txt("頒發日期：${cert.dateLabel}", RefType.s13, RefColors.textSecondary)
                StatusBadge(if (claimed) "✓ 已領取" else "待領取", if (claimed) RefColors.successSoft else RefColors.chipSelectedBg, if (claimed) RefColors.successInk else RefColors.chipSelectedText)
            }
            if (!claimed) {
                AaPrimaryButton("領取證書", {
                    store.claimCertificate(cert.id)
                    store.showToast("已領取證書（示範）")
                })
            }
            SecondaryButton("保存證書", { store.showToast("已準備儲存（示範）") }, Modifier.fillMaxWidth())
            Spacer(Modifier.height(12.dp))
        }
    }
}
