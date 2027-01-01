package com.aimeee.refui.screens

import androidx.compose.foundation.Canvas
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
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.i18n.Lang
import com.aimeee.refui.i18n.Strings
import com.aimeee.refui.state.ChatMsg
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun ChatPickScreen() {
    val store = LocalStore.current
    val lang = store.lang.value
    AimeeeScaffold(
        title = Strings.t("chat.pick", lang),
        onBack = { store.popRoute() },
        ownFooter = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                AaPrimaryButton(Strings.t("chat.start", lang), { store.pushRoute("/proto/chat") })
                SecondaryButton(Strings.t("chat.skip", lang), { store.pushRoute("/proto/chat") }, Modifier.fillMaxWidth(), height = 40.dp)
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            Txt("揀一位最啱你而家需要嘅 AI 顧問", RefType.s14, RefColors.textSecondary)
            FakeData.advisors.forEach { ad ->
                val sel = store.selectedAdvisorId.value == ad.id
                SectionCard(
                    bg = if (sel) RefColors.chipSelectedBg else RefColors.surfaceCard,
                    borderColor = if (sel) RefColors.chipSelectedBorder else RefColors.hairlineCool,
                    onClick = { store.selectedAdvisorId.value = ad.id }
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        AvatarDisc(ad.nameZh, avatarTint(ad.tint), 52.dp)
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt(if (lang == Lang.en) ad.nameEn else ad.nameZh, RefType.s16, RefColors.ink, FontWeight.Bold)
                            Txt(if (lang == Lang.en) ad.roleEn else ad.roleZh, RefType.s13, RefColors.textSecondary)
                        }
                        Txt(if (sel) "✓" else "○", RefType.s20, if (sel) RefColors.orangeInk else RefColors.textSecondary, FontWeight.Bold)
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun ChatScreen() {
    val store = LocalStore.current
    val lang = store.lang.value
    val advisor = FakeData.advisors.firstOrNull { it.id == store.selectedAdvisorId.value } ?: FakeData.advisors.first()
    var showConsent by remember { mutableStateOf(!store.aiConsentGiven.value) }
    var consentChecked by remember { mutableStateOf(false) }
    var input by remember { mutableStateOf("") }
    var quotaSheet by remember { mutableStateOf(false) }
    var dislikeForId by remember { mutableStateOf<String?>(null) }
    var dislikeReason by remember { mutableStateOf("內容唔準確") }
    var dislikeNote by remember { mutableStateOf("") }

    fun send(text: String) {
        val t = text.trim()
        if (t.isEmpty()) return
        store.chatMessages.value = store.chatMessages.value + ChatMsg(store.nextId("msg"), fromUser = true, text = t)
        input = ""
        val reply = when {
            t.contains("課程") || t.contains("比較") -> ChatMsg(
                store.nextId("msg"), false,
                "明白你想幫小朋友揀課程！可以睇下我哋嘅重點課程（例如陶藝、STEAM），有詳細節數同每節價錢比較：「${t.take(10)}」呢個方向好實在。",
                cardTitle = "查看課程比較同課程列表 ›", cardRoute = "/proto/courses"
            )
            t.contains("活動") || t.contains("週末") -> ChatMsg(
                store.nextId("msg"), false,
                "週末想輕鬆啲嘅話，我幫你搵到幾個親子活動，例如手作工作坊或者戶外尋寶日，適合唔同年齡小朋友：",
                cardTitle = "查看本週親子活動 ›", cardRoute = "/proto/play/activities"
            )
            else -> ChatMsg(
                store.nextId("msg"), false,
                "你提到「${t.take(12)}」，其實每日 5 分鐘嘅親子小遊戲已經好有幫助！呢個 7 天任務包專為 ${FakeData.taskPack.ageLabel} 小朋友設計，你可以同小朋友一齊試吓：",
                cardTitle = FakeData.taskPack.title + " ›", cardRoute = "/proto/tasks"
            )
        }
        store.chatMessages.value = store.chatMessages.value + reply
    }

    AimeeeScaffold(
        showTopBar = false,
        ownFooter = {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.weight(1f)) {
                    RefTextField(input, { input = it }, "同${advisor.nameZh}講啲嘢…")
                }
                Box(
                    modifier = Modifier.size(48.dp).clip(CircleShape).background(aaCtaBrush)
                        .clickable { send(input) },
                    contentAlignment = Alignment.Center
                ) { Txt("↑", RefType.s22, RefColors.surfaceCard, FontWeight.Bold) }
            }
        },
        overlay = {
            if (showConsent) {
                SheetOverlay({}) {
                    Txt(Strings.t("chat.consentTitle", lang), RefType.s22, RefColors.ink, FontWeight.Bold)
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Txt("• AI 會利用對話內容為你提供教養同課程建議（本地示範，唔會上傳網絡）。", RefType.s13, RefColors.textSecondary)
                        Txt("• AI 建議只供參考，醫療、法律等重要決定請諮詢專業人士。", RefType.s13, RefColors.textSecondary)
                        Txt("• 請避免輸入小朋友身份證號碼、完整住址等敏感個人資料。", RefType.s13, RefColors.textSecondary)
                    }
                    Row(
                        modifier = Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.peachSoft)
                            .clickable { consentChecked = !consentChecked }.padding(12.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Txt(if (consentChecked) "☑" else "□", RefType.s22, RefColors.orangeInk, FontWeight.Bold)
                        Spacer(Modifier.width(10.dp))
                        Txt(Strings.t("chat.consentCheck", lang), RefType.s14, RefColors.ink, FontWeight.Medium)
                    }
                    AaPrimaryButton(Strings.t("chat.consentAgree", lang), {
                        if (consentChecked) {
                            store.aiConsentGiven.value = true
                            showConsent = false
                        }
                    }, enabled = consentChecked)
                    SecondaryButton(Strings.t("chat.consentLater", lang), { store.popRoute() }, Modifier.fillMaxWidth())
                }
            }
            if (quotaSheet) {
                val target = when (store.userTier.value) { "free" -> "vip"; "vip" -> "svip"; else -> "ssvip" }
                val targetPlan = FakeData.membershipPlans.first { it.tier == target && it.billing == "monthly" }
                CenterOverlay({ quotaSheet = false }) {
                    Txt("今日 AI 提問次數已用完", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt(
                        "你今日同「${advisor.nameZh}」傾計嘅配額已經用完啦！升級 ${target.uppercase()} 後，每日 AI 提問次數提升至 ${targetPlan.dailyAiQuotaLabel} 次。",
                        RefType.s14, RefColors.ink
                    )
                    AaPrimaryButton("去開通 ${target.uppercase()}", {
                        quotaSheet = false
                        store.pushRoute("/proto/vip?tier=$target")
                    })
                    SecondaryButton("知道啦", { quotaSheet = false }, Modifier.fillMaxWidth())
                }
            }
            dislikeForId?.let { mid ->
                SheetOverlay({ dislikeForId = null }) {
                    Txt("點踩反饋", RefType.s20, RefColors.ink, FontWeight.Bold)
                    Txt("選擇原因", RefType.s14, RefColors.textSecondary)
                    Row(Modifier.horizontalScrollCompatChat()) {
                        listOf("內容唔準確", "太長", "太生硬", "答非所問").forEach { r ->
                            PillChip(r, dislikeReason == r, { dislikeReason = r })
                            Spacer(Modifier.width(8.dp))
                        }
                    }
                    RefTextField(dislikeNote, { dislikeNote = it }, "其他意見（選填）")
                    AaPrimaryButton("提交", {
                        store.dislikedIds.value = store.dislikedIds.value + mid
                        dislikeForId = null
                        dislikeNote = ""
                        store.showToast("多謝你嘅意見")
                    })
                    SecondaryButton("取消", { dislikeForId = null }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.fillMaxSize()) {
            Row(
                modifier = Modifier.fillMaxWidth().height(52.dp).padding(horizontal = 12.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Box(Modifier.size(36.dp).clip(CircleShape).clickable { store.popRoute() }, contentAlignment = Alignment.Center) {
                    Txt("‹", RefType.s28, RefColors.ink)
                }
                Row(
                    modifier = Modifier.weight(1f).clip(RefShapes.pill).background(RefColors.peachActionBg)
                        .clickable { store.pushRoute("/proto/chat/pick") }.padding(horizontal = 12.dp, vertical = 8.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    AvatarDisc(advisor.nameZh, RefColors.surfaceCard, 24.dp)
                    Spacer(Modifier.width(6.dp))
                    Txt(if (lang == Lang.en) advisor.nameEn else advisor.nameZh, RefType.s13, RefColors.peachActionText, FontWeight.Bold, Modifier.weight(1f), maxLines = 1)
                    Txt("▾", RefType.s12, RefColors.peachActionText)
                }
                Spacer(Modifier.width(6.dp))
                Box(
                    modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard)
                        .border(1.dp, RefColors.hairlineCool, RefShapes.pill)
                        .clickable {
                            if (store.userTier.value == "ssvip") {
                                store.showToast("SSVIP 每日 AI 提問係無限（示範設定）")
                            } else {
                                quotaSheet = true
                            }
                        }.padding(horizontal = 10.dp, vertical = 6.dp)
                ) { Txt("模擬配額", RefType.s12, RefColors.orangeInk, FontWeight.Medium, maxLines = 1) }
            }

            Column(
                modifier = Modifier.weight(1f).fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                BubbleRow(isUser = false) {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Txt("Hello Agnes！今日想傾啲咩？我可以陪你睇課程、活動或者日常教養問題。", RefType.s14, RefColors.ink)
                    }
                }
                Row(Modifier.fillMaxWidth().horizontalScrollCompatChat(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("點樣陪 2 歲小朋友玩？", "幫我比較課程", "俾個週末親子活動建議").forEach { s ->
                        PillChip(s, false, { send(s) }, height = 32.dp)
                    }
                }

                store.chatMessages.value.filter { it.id != "m-init" }.forEach { msg ->
                    BubbleRow(isUser = msg.fromUser) {
                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            Txt(msg.text, RefType.s14, if (msg.fromUser) RefColors.ink else RefColors.ink)
                            if (msg.cardTitle != null && msg.cardRoute != null) {
                                Row(
                                    modifier = Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.peachSoft)
                                        .clickable { store.pushRoute(msg.cardRoute!!) }.padding(10.dp),
                                    verticalAlignment = Alignment.CenterVertically
                                ) {
                                    Txt(msg.cardTitle, RefType.s13, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.weight(1f))
                                    Txt("›", RefType.s16, RefColors.orangeInk)
                                }
                            }
                        }
                    }
                    if (!msg.fromUser) {
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            val liked = msg.id in store.likedIds.value
                            Row(
                                modifier = Modifier.clip(RefShapes.pill).background(if (liked) RefColors.chipSelectedBg else RefColors.surfaceCard)
                                    .border(1.dp, RefColors.hairlineCool, RefShapes.pill)
                                    .clickable {
                                        store.likedIds.value = store.likedIds.value + msg.id
                                        store.showToast("多謝你嘅鼓勵")
                                    }.padding(horizontal = 10.dp, vertical = 4.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                ThumbIcon(up = true, color = if (liked) RefColors.ctaStart else RefColors.textSecondary)
                                Spacer(Modifier.width(4.dp))
                                Txt("有幫到", RefType.s11, if (liked) RefColors.ctaStart else RefColors.textSecondary)
                            }
                            Row(
                                modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard)
                                    .border(1.dp, RefColors.hairlineCool, RefShapes.pill)
                                    .clickable { dislikeForId = msg.id; dislikeReason = "內容唔準確" }.padding(horizontal = 10.dp, vertical = 4.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                ThumbIcon(up = false, color = RefColors.textSecondary)
                                Spacer(Modifier.width(4.dp))
                                Txt("反饋", RefType.s11, RefColors.textSecondary)
                            }
                        }
                    }
                }
                Spacer(Modifier.height(8.dp))
            }
        }
    }
}

@Composable
private fun Modifier.horizontalScrollCompatChat(): Modifier = this.horizontalScroll(rememberScrollState())

@Composable
private fun BubbleRow(isUser: Boolean, content: @Composable () -> Unit) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = if (isUser) Arrangement.End else Arrangement.Start
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(0.84f).clip(RefShapes.r20)
                .background(if (isUser) RefColors.chipSelectedBg else RefColors.surfaceCard)
                .then(if (isUser) Modifier else Modifier.border(1.dp, RefColors.hairlineCool, RefShapes.r20))
                .padding(14.dp)
        ) { content() }
    }
}

@Composable
private fun ThumbIcon(up: Boolean, color: Color) {
    Canvas(Modifier.size(14.dp)) {
        val p = Path().apply {
            if (up) {
                moveTo(size.width * 0.2f, size.height * 0.5f)
                lineTo(size.width * 0.45f, size.height * 0.2f)
                lineTo(size.width * 0.6f, size.height * 0.25f)
                lineTo(size.width * 0.55f, size.height * 0.5f)
                lineTo(size.width * 0.85f, size.height * 0.5f)
                lineTo(size.width * 0.8f, size.height * 0.85f)
                lineTo(size.width * 0.2f, size.height * 0.85f)
                close()
            } else {
                moveTo(size.width * 0.2f, size.height * 0.5f)
                lineTo(size.width * 0.45f, size.height * 0.8f)
                lineTo(size.width * 0.6f, size.height * 0.75f)
                lineTo(size.width * 0.55f, size.height * 0.5f)
                lineTo(size.width * 0.85f, size.height * 0.5f)
                lineTo(size.width * 0.8f, size.height * 0.15f)
                lineTo(size.width * 0.2f, size.height * 0.15f)
                close()
            }
        }
        drawPath(p, color, style = Stroke(width = 1.6.dp.toPx()))
    }
}

@Composable
fun VipScreen(tierParam: String?, billingParam: String?) {
    val store = LocalStore.current
    var tier by remember(tierParam) { mutableStateOf(tierParam ?: "vip") }
    var billing by remember(billingParam) { mutableStateOf(billingParam ?: "monthly") }
    var paySheet by remember { mutableStateOf(false) }

    val tiers = listOf("vip", "svip", "ssvip")
    val tIdx = tiers.indexOf(tier).coerceAtLeast(0)
    val bIdx = if (billing == "yearly") 1 else 0
    val plan = FakeData.membershipPlans.firstOrNull { it.tier == tiers[tIdx] && it.billing == (if (bIdx == 1) "yearly" else "monthly") }
        ?: FakeData.membershipPlans.first()

    AimeeeScaffold(
        title = "會員方案",
        onBack = { store.popRoute() },
        ownFooter = {
            AaPrimaryButton("立即開通 ${plan.tierLabel} · HK$${plan.priceHkd}", { paySheet = true })
        },
        overlay = {
            if (paySheet) {
                SheetOverlay({ paySheet = false }) {
                    Txt("模擬開通，不會扣款", RefType.s22, RefColors.ink, FontWeight.Bold)
                    Txt("方案：${plan.tierLabel}（${if (billing == "yearly") "年費" else "月費"}）・價錢 HK$${plan.priceHkd}", RefType.s14, RefColors.ink)
                    Txt("確認後只會更新呢個 App 入面嘅會員狀態，方便你測試 AI 配額同權益頁面。", RefType.s13, RefColors.textSecondary)
                    AaPrimaryButton("確認模擬開通", {
                        store.userTier.value = tier
                        paySheet = false
                        store.showToast("已模擬開通 ${plan.tierLabel}（示範）")
                    })
                    SecondaryButton("取消", { paySheet = false }, Modifier.fillMaxWidth())
                }
            }
        }
    ) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SegmentedPills(listOf("VIP", "SVIP", "SSVIP"), tIdx, { tier = tiers[it] })
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                listOf("monthly" to "月費", "yearly" to "年費").forEach { (k, label) ->
                    val sel = billing == k
                    SectionCard(
                        modifier = Modifier.weight(1f),
                        bg = if (sel) RefColors.chipSelectedBg else RefColors.surfaceCard,
                        borderColor = if (sel) RefColors.chipSelectedBorder else RefColors.hairlineCool,
                        onClick = { billing = k }
                    ) {
                        Txt(label, RefType.s16, if (sel) RefColors.chipSelectedText else RefColors.ink, FontWeight.Bold)
                    }
                }
            }
            if (plan.hasBonusGiftStrip) {
                Row(
                    modifier = Modifier.fillMaxWidth().clip(RefShapes.r16).background(RefColors.statusPlanned.soft).padding(12.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    StatusBadge("限時贈送", RefColors.statusPlanned.ring, RefColors.surfaceCard)
                    Spacer(Modifier.width(10.dp))
                    Txt("開通即送親子體驗禮包乙份（示範禮品）", RefType.s13, RefColors.statusPlanned.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                }
            }
            SectionCard(padding = 20.dp) {
                Row(verticalAlignment = Alignment.Bottom) {
                    Txt("HK$${plan.priceHkd}", RefType.s34, RefColors.orangeInk, FontWeight.Bold)
                    Spacer(Modifier.width(10.dp))
                    Txt("/ ${if (billing == "yearly") "年" else "月"}", RefType.s14, RefColors.textSecondary)
                    Spacer(Modifier.weight(1f))
                    Txt("原價 HK$${plan.originalPriceHkd}", RefType.s13, RefColors.textSecondary, decoration = TextDecoration.LineThrough)
                }
                if (billing == "yearly") {
                    Txt("折合每月 HK$${plan.monthlyEquivHkd}（月均計）", RefType.s13, RefColors.accentText, FontWeight.Medium)
                }
                Txt("每日 AI 提問次數：${plan.dailyAiQuotaLabel}", RefType.s14, RefColors.ink, FontWeight.Medium)
                if (store.userTier.value == tier) {
                    StatusBadge("✓ 目前已開通 ${plan.tierLabel}", RefColors.successSoft, RefColors.successInk)
                    SecondaryButton("返回我的頁面", { store.navigateRoot("/proto/me") }, Modifier.fillMaxWidth(), height = 38.dp)
                }
            }
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                SectionCard(modifier = Modifier.weight(1f), bg = RefColors.peachSoft, borderColor = null) {
                    Txt("更多親子靈感", RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt("解鎖專屬課程與活動資訊", RefType.s12, RefColors.textSecondary)
                }
                SectionCard(modifier = Modifier.weight(1f), bg = RefColors.lavenderSoft, borderColor = null) {
                    Txt("AI 貼心陪伴", RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt("隨時問你嘅專屬顧問", RefType.s12, RefColors.textSecondary)
                }
            }
            SectionCard {
                Txt("權益比較", RefType.s18, RefColors.ink, FontWeight.Bold)
                val vipM = FakeData.membershipPlans.first { it.tier == "vip" && it.billing == "monthly" }
                val svipM = FakeData.membershipPlans.first { it.tier == "svip" && it.billing == "monthly" }
                val ssvipM = FakeData.membershipPlans.first { it.tier == "ssvip" && it.billing == "monthly" }
                Row {
                    Txt("權益項目", RefType.s12, RefColors.textSecondary, modifier = Modifier.weight(1.2f))
                    listOf("VIP" to vipM.tier, "SVIP" to svipM.tier, "SSVIP" to ssvipM.tier).forEach { (l, tk) ->
                        Txt(l, RefType.s12, if (tk == tier) RefColors.orangeInk else RefColors.textSecondary, FontWeight.Bold, modifier = Modifier.weight(1f))
                    }
                }
                LineDivider()
                val rows = listOf(
                    listOf("AI 提問次數", vipM.dailyAiQuotaLabel, svipM.dailyAiQuotaLabel, ssvipM.dailyAiQuotaLabel),
                    listOf("專屬顧問選擇", "基本", "全部", "全部"),
                    listOf("課程報名優惠", "部分", "更多", "尊享"),
                    listOf("會員專屬活動", "—", "✓", "✓")
                )
                rows.forEach { r ->
                    Row(Modifier.padding(vertical = 6.dp)) {
                        r.forEachIndexed { i, cell -> Txt(cell, RefType.s12, if (i == 0) RefColors.ink else RefColors.textSecondary, modifier = Modifier.weight(if (i == 0) 1.2f else 1f)) }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}
