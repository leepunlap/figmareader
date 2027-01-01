package com.aimeee.refui.screens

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
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.i18n.Lang
import com.aimeee.refui.i18n.Strings
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*
import java.util.Calendar

@Composable
private fun roleBandColor(roleId: String) = when (roleId) {
    "helper" -> RefColors.lavenderSoft
    "nanny" -> RefColors.peachSoft
    "grandparent" -> RefColors.softMint
    "driver" -> RefColors.skySoft
    "staff" -> RefColors.chipSelectedBg
    else -> RefColors.peachSoft
}

@Composable
private fun ModeShell(roleId: String, personName: String, content: @Composable () -> Unit) {
    val store = LocalStore.current
    val role = FakeData.roles.firstOrNull { it.id == roleId } ?: FakeData.roles.first()
    val hour = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
    val greeting = if (hour < 12) "早晨" else "你好"
    val lang = store.lang.value

    AimeeeScaffold(showTopBar = false, background = RefColors.pageBg) { mod ->
        Column(mod.fillMaxSize().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            Column(Modifier.fillMaxWidth().background(roleBandColor(roleId)).padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Spacer(Modifier.height(4.dp))
                Row(verticalAlignment = Alignment.CenterVertically) {
                    StatusBadge(role.labelZh, RefColors.surfaceCard, RefColors.ink)
                    Spacer(Modifier.weight(1f))
                    Txt(if (lang == Lang.en) "繁中" else "EN", RefType.s12, RefColors.orangeInk, FontWeight.Bold, modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard).clickable { store.lang.value = if (lang == Lang.en) Lang.zhHK else Lang.en }.padding(horizontal = 10.dp, vertical = 6.dp))
                    Spacer(Modifier.width(8.dp))
                    Box(Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard).clickable { store.navigateRoot("/proto/hub") }.padding(horizontal = 12.dp, vertical = 6.dp)) {
                        Txt("切換角色", RefType.s12, RefColors.orangeInk, FontWeight.Bold)
                    }
                }
                Txt("$greeting，$personName", RefType.s28, RefColors.ink, FontWeight.Bold)
                Txt(role.labelEn, RefType.s13, RefColors.textSecondary)
            }
            Column(Modifier.padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
                content()
                Spacer(Modifier.height(20.dp))
            }
        }
    }
}

@Composable
fun HelperHomeScreen() {
    val store = LocalStore.current
    val lang = store.lang.value
    var rangeIdx by remember { mutableStateOf(0) }

    ModeShell("helper", "Siti") {
        val ranges = listOf(Strings.t("helper.today", lang), Strings.t("helper.7days", lang), Strings.t("helper.30days", lang))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            ranges.forEachIndexed { i, r -> PillChip(r, rangeIdx == i, { rangeIdx = i }, Modifier.weight(1f)) }
        }
        SectionCard {
            Txt(Strings.t("helper.todayPlan", lang), RefType.s20, RefColors.ink, FontWeight.Bold)
            val baseEvents = FakeData.sisEvents.filter { it.weekOffset == 0 }.let {
                if (rangeIdx == 0) it.take(3) else FakeData.sisEvents
            }
            baseEvents.forEach { ev ->
                val done = ev.id in store.helperDoneIds.value
                Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("${ev.start}・${ev.title}", RefType.s14, if (done) RefColors.textSecondary else RefColors.ink, FontWeight.Medium)
                        Txt(ev.subtitle, RefType.s12, RefColors.textSecondary)
                    }
                    if (done) StatusBadge("✓ ${Strings.t("helper.done", lang)}", RefColors.successSoft, RefColors.successInk)
                    else SecondaryButton(Strings.t("helper.done", lang), { store.helperDoneIds.value = store.helperDoneIds.value + ev.id }, height = 34.dp)
                }
                LineDivider()
            }
        }
        SectionCard(bg = RefColors.chipSelectedBg, borderColor = RefColors.chipSelectedBorder, onClick = { store.pushRoute("/proto/helper/log") }) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Txt("Log", RefType.s22, RefColors.chipSelectedText, FontWeight.Bold)
                    Txt(if (lang == Lang.en) "Breastfeed, Bottle, Sleep, Nappy…" else "快記餵奶、睡眠、尿片等紀錄", RefType.s13, RefColors.textSecondary)
                }
                Txt("›", RefType.s28, RefColors.orangeInk, FontWeight.Bold)
            }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/helper/leave") }) { Txt(Strings.t("helper.leave", lang), RefType.s16, RefColors.ink, FontWeight.Bold) }
            SectionCard(modifier = Modifier.weight(1f), onClick = { store.pushRoute("/proto/helper/family") }) { Txt(Strings.t("helper.family", lang), RefType.s16, RefColors.ink, FontWeight.Bold) }
        }
        SecondaryButton(if (lang == Lang.en) "Switch to parent view" else "切去家長視角", { store.setRole("parent") }, Modifier.fillMaxWidth())
    }
}

@Composable
fun HelperSubScreen(kind: String) {
    val store = LocalStore.current
    ModeShell("helper", "Siti") {
        SectionCard {
            Txt(if (kind == "leave") "Leave / 放假申請" else "Family / 家庭資料", RefType.s20, RefColors.ink, FontWeight.Bold)
            if (kind == "leave") {
                Txt("Siti・固定休息日：逢星期日\n已批核假期：1月7日 至 1月13日（返印尼探屋企人）", RefType.s14, RefColors.ink)
                SecondaryButton("申請放假（示範）", { store.showToast("已提交放假申請（本地示範）") }, Modifier.fillMaxWidth())
            } else {
                Txt("家庭成員：Agnes、Ethan、Mia、晴晴\n緊急聯絡：Agnes（假資料）", RefType.s14, RefColors.ink)
            }
        }
        SecondaryButton("返回姐姐首頁", { store.navigateRoot("/proto/helper") }, Modifier.fillMaxWidth())
    }
}

@Composable
fun HelperLogScreen() {
    val store = LocalStore.current
    val lang = store.lang.value
    var childId by remember { mutableStateOf("c3") }
    var kind by remember { mutableStateOf("bottle") }
    var amount by remember { mutableStateOf(120) }
    var note by remember { mutableStateOf("") }
    var savedBanner by remember { mutableStateOf(false) }

    val kinds = listOf(
        Triple("breastfeed", "helper.breastfeed", "哺"),
        Triple("bottle", "helper.bottle", "瓶"),
        Triple("pump", "helper.pump", "泵"),
        Triple("sleep", "helper.sleep", "眠"),
        Triple("nappy", "helper.nappy", "片"),
        Triple("temp", "helper.temp", "溫"),
        Triple("medicine", "helper.medicine", "藥"),
        Triple("growth", "helper.growth", "長")
    )

    ModeShell("helper", "Siti") {
        SectionCard {
            Txt(Strings.t("helper.whichChild", lang), RefType.s16, RefColors.ink, FontWeight.Bold)
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                store.childrenList.value.take(4).forEach { c ->
                    PillChip(c.name, childId == c.id, { childId = c.id })
                }
            }
        }

        Txt(Strings.t("helper.childLog", lang), RefType.s18, RefColors.ink, FontWeight.Bold)
        kinds.chunked(4).forEach { rowItems ->
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                rowItems.forEach { (k, labelKey, glyph) ->
                    val sel = kind == k
                    Column(
                        modifier = Modifier.weight(1f).clip(RefShapes.r16)
                            .background(if (sel) RefColors.chipSelectedBg else RefColors.surfaceCard)
                            .border(1.dp, if (sel) RefColors.chipSelectedBorder else RefColors.hairlineCool, RefShapes.r16)
                            .clickable { kind = k; amount = if (k == "sleep") 60 else if (k == "temp") 36 else if (k == "growth") 65 else 120; savedBanner = false }
                            .padding(vertical = 12.dp, horizontal = 4.dp),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Txt(glyph, RefType.s18, RefColors.orangeInk, FontWeight.Bold)
                        Spacer(Modifier.height(4.dp))
                        Txt(Strings.t(labelKey, lang), RefType.s11, RefColors.ink, FontWeight.Medium, maxLines = 2)
                    }
                }
            }
        }

        SectionCard {
            val summaryPreview = when (kind) {
                "breastfeed" -> if (lang == Lang.en) "Breastfeed ${amount / 5} min" else "埋身餵奶 ${amount / 5} 分鐘"
                "bottle" -> if (lang == Lang.en) "Bottle $amount mL" else "樽餵 $amount mL"
                "pump" -> if (lang == Lang.en) "Pump $amount mL" else "泵奶 $amount mL"
                "sleep" -> if (lang == Lang.en) "Sleep $amount min" else "睡眠 $amount 分鐘"
                "nappy" -> if (lang == Lang.en) "Nappy wet" else "尿片・濕尿片"
                "temp" -> if (lang == Lang.en) "Temp 36.5°C" else "體溫 36.5°C"
                "medicine" -> if (lang == Lang.en) "Medicine: ${note.ifBlank { "Vitamin D" }}" else "藥物：${note.ifBlank { "維他命滴劑" }}"
                else -> if (lang == Lang.en) "Weight 6.5 kg" else "體重 6.5 kg"
            }
            Txt(summaryPreview, RefType.s18, RefColors.orangeInk, FontWeight.Bold)
            if (kind in listOf("breastfeed", "bottle", "pump", "sleep")) {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    SecondaryButton("−10", { amount = (amount - 10).coerceAtLeast(10) }, Modifier.weight(1f), height = 38.dp)
                    SecondaryButton("＋10", { amount += 10 }, Modifier.weight(1f), height = 38.dp)
                }
            }
            if (kind == "medicine") {
                RefTextField(note, { note = it }, if (lang == Lang.en) "Medicine note" else "藥物名稱")
            }
            AaPrimaryButton(Strings.t("helper.save", lang), {
                store.addBabyLog(childId, kind, summaryPreview, timeLabel = if (lang == Lang.en) "Just now" else "剛剛", byLabel = "姐姐 Siti", dayOffset = 0)
                savedBanner = true
            })
            if (savedBanner) {
                Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.successSoft).padding(12.dp)) {
                    Txt(Strings.t("helper.saved", lang), RefType.s13, RefColors.successInk, FontWeight.Bold)
                }
            }
        }

        AaPrimaryButton("睇家長視角（切去家長姐姐日程）", {
            store.roleId.value = "parent"
            store.lang.value = Lang.zhHK
            store.navigateRoot("/proto/calendar/helper?tab=child-records")
        }, solidColor = RefColors.whatsappGreen)

        Txt(if (lang == Lang.en) "Today's entries" else "今日已記錄", RefType.s16, RefColors.ink, FontWeight.Bold)
        val todayLogs = store.babyLogs.value.filter { it.childId == childId && it.dayOffset == 0 }.asReversed()
        todayLogs.forEach { l ->
            SectionCard(padding = 12.dp) {
                Row {
                    Column(Modifier.weight(1f)) {
                        Txt(l.summary, RefType.s14, RefColors.ink, FontWeight.Medium)
                        Txt(l.byLabel, RefType.s12, RefColors.textSecondary)
                    }
                    Txt(l.timeLabel, RefType.s12, RefColors.orangeInk)
                }
            }
        }
    }
}

@Composable
fun NannyScreen() {
    val store = LocalStore.current
    var emergency by remember { mutableStateOf(false) }
    ModeShell("nanny", "陳姨") {
        SectionCard {
            Txt("陪月快速紀錄", RefType.s18, RefColors.ink, FontWeight.Bold)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf("餵奶" to "bottle", "睡眠" to "sleep", "尿片" to "nappy").forEach { (label, k) ->
                    PillChip(label, false, { store.addBabyLog("c3", k, "$label（陪月記錄）"); store.showToast("已幫 BB 記一筆") }, Modifier.weight(1f))
                }
            }
            SecondaryButton("查看完整寶寶記錄 ›", { store.pushRoute("/proto/parenting/baby-log") }, Modifier.fillMaxWidth())
        }
        SectionCard {
            Txt("照顧須知", RefType.s18, RefColors.ink, FontWeight.Bold)
            Txt("無已知過敏（示範）\n作息時間：午後小睡約 2:30pm\n注意：沖調奶粉後要先滴手腕試溫。", RefType.s14, RefColors.ink)
        }
        SectionCard(borderColor = RefColors.danger) {
            Txt("緊急求助提示", RefType.s18, RefColors.danger, FontWeight.Bold)
            Txt("如遇緊急情況，請先致電 999 再通知家長（示範按鈕不會撥出電話）。", RefType.s13, RefColors.textSecondary)
            SecondaryButton("999 緊急求助（示範）", { emergency = true }, Modifier.fillMaxWidth())
        }
        if (emergency) {
            CenterOverlay({ emergency = false }) {
                Txt("示範：緊急求助 999", RefType.s20, RefColors.ink, FontWeight.Bold)
                Txt("呢個係本地原型示範，按「關閉」返回，絕不會撥出任何電話。", RefType.s14, RefColors.textSecondary)
                AaPrimaryButton("關閉", { emergency = false })
            }
        }
    }
}

@Composable
fun GrandparentScreen() {
    val store = LocalStore.current
    CompositionLocalProvider(LocalFontDelta provides RefType.grandparentDelta) {
        ModeShell("grandparent", "爺爺") {
            var grandchild by remember { mutableStateOf("Ethan") }
            var question by remember { mutableStateOf("") }
            var reply by remember { mutableStateOf<String?>(null) }

            SectionCard {
                Txt("孫仔女", RefType.s16, RefColors.ink, FontWeight.Bold)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("Ethan", "Mia").forEach { n -> PillChip(n, grandchild == n, { grandchild = n }, Modifier.weight(1f), height = 44.dp) }
                }
            }
            SectionCard {
                Txt("問 Aimee", RefType.s20, RefColors.ink, FontWeight.Bold)
                RefTextField(question, { question = it }, "想問咩？例如點樣陪佢讀書")
                AaPrimaryButton("問 Aimee", { reply = "Aimee：陪 $grandchild 睇繪本嗰陣，慢慢讀一次再問佢鍾意邊一頁，好開心又輕鬆！" })
                reply?.let { Txt(it, RefType.s16, RefColors.ink) }
            }
            SectionCard {
                Txt("家長交帶事項：放學後記得飲水同食水果", RefType.s18, RefColors.ink, FontWeight.Bold)
                val current = store.handoffReplies.value["h1"]
                if (current != null) StatusBadge("已回覆：$current", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("睇咗", "有疑問", "唔方便").forEach { opt ->
                        PillChip(opt, current == opt, { store.handoffReplies.value = store.handoffReplies.value + ("h1" to opt) }, Modifier.weight(1f), height = 44.dp)
                    }
                }
            }
        }
    }
}

@Composable
fun DriverScreen() {
    val store = LocalStore.current
    ModeShell("driver", "陳生") {
        val trips = listOf(
            Triple("t1", "07:45 接送", "屋企樓下 → Ethan 幼稚園"),
            Triple("t2", "15:15 接放學", "幼稚園正門 → 屋企"),
            Triple("t3", "17:30 興趣班接送", "屋企 → 上環文娛中心")
        )
        trips.forEach { (id, time, route) ->
            SectionCard {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Txt(time, RefType.s18, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                    val arrived = id in store.driverArrivedIds.value
                    val departed = id in store.driverDoneIds.value
                    StatusBadge(if (arrived) "已到達" else if (departed) "出發中" else "待出發", if (arrived) RefColors.successSoft else RefColors.chipSelectedBg, if (arrived) RefColors.successInk else RefColors.chipSelectedText)
                }
                Txt(route, RefType.s14, RefColors.textSecondary)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    SecondaryButton("出發", { store.driverDoneIds.value = store.driverDoneIds.value + id }, Modifier.weight(1f), height = 38.dp)
                    SecondaryButton("已到達", { store.driverArrivedIds.value = store.driverArrivedIds.value + id }, Modifier.weight(1f), height = 38.dp)
                }
            }
        }
    }
}

@Composable
fun StaffScreen() {
    val store = LocalStore.current
    var code by remember { mutableStateOf("4821") }
    var foundId by remember { mutableStateOf<String?>(null) }
    var searched by remember { mutableStateOf(false) }
    var showUsed by remember { mutableStateOf(false) }

    ModeShell("staff", "門市職員") {
        SectionCard {
            Txt("掃描 / 輸入核銷碼", RefType.s18, RefColors.ink, FontWeight.Bold)
            RefTextField(code, { code = it.filter { ch -> ch.isDigit() }.take(8) }, "輸入 4 位尾數（例：4821）")
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                listOf("4821", "9012", "3377").forEach { c -> PillChip("填入 $c", code == c, { code = c }, Modifier.weight(1f)) }
            }
            AaPrimaryButton("查詢票券", {
                searched = true
                foundId = store.orders.value.firstOrNull { it.codeLast4 == code.trim() }?.id
            })
        }
        if (searched && foundId == null) {
            EmptyStateCard("搵唔到呢個核銷碼", "試下 4821（待使用訂單）。")
        }
        foundId?.let { fid ->
            val order = store.orders.value.firstOrNull { it.id == fid }
            if (order != null) {
                val used = order.voucherState == "used"
                SectionCard(borderColor = if (used) RefColors.statusLive.ring else RefColors.chipSelectedBorder) {
                    Row { Txt(order.title, RefType.s18, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f)); StatusBadge(if (used) "已核銷" else "待使用", if (used) RefColors.successSoft else RefColors.chipSelectedBg, if (used) RefColors.successInk else RefColors.chipSelectedText) }
                    Txt("金額 HK$${order.amountHkd}・${order.qty}張・尾碼 ****${order.codeLast4}", RefType.s13, RefColors.textSecondary)
                    if (used) {
                        Txt("✓ 已核銷（已更新到訂單 voucherState）", RefType.s16, RefColors.successInk, FontWeight.Bold)
                    } else {
                        AaPrimaryButton("確認核銷", { store.setOrderVoucher(order.id, "used"); store.showToast("核銷完成！訂單已更新為已使用") })
                    }
                }
            }
        }
        SecondaryButton(if (showUsed) "收起核銷紀錄" else "查看今日核銷紀錄（${store.orders.value.count { it.voucherState == "used" }} 筆）", { showUsed = !showUsed }, Modifier.fillMaxWidth())
        if (showUsed) {
            store.orders.value.filter { it.voucherState == "used" }.forEach { o ->
                SectionCard(padding = 12.dp) { Txt("${o.title}・尾碼 ${o.codeLast4}", RefType.s14, RefColors.ink) }
            }
        }
        Txt("家長「我的」頁嘅核銷選單維持 roundTwo 提示；核銷功能集中喺職員角色測試。", RefType.s12, RefColors.textSecondary)
    }
}

@Composable
fun SignInScreen() {
    val store = LocalStore.current
    var phone by remember { mutableStateOf("+852 9000 0001") }
    var otpSent by remember { mutableStateOf(false) }
    var otp by remember { mutableStateOf("") }
    var consent by remember { mutableStateOf(false) }

    Column(modifier = Modifier.fillMaxSize().background(RefColors.pageBg).statusBarsPadding().verticalScroll(rememberScrollState()).padding(24.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
        Spacer(Modifier.height(20.dp))
        Txt("Aimeee", RefType.s34, RefColors.ctaStart, FontWeight.Bold)
        Txt("你嘅親子成長夥伴（本地參考 UI）", RefType.s14, RefColors.textSecondary)

        SectionCard {
            Txt("手機號碼", RefType.s14, RefColors.ink, FontWeight.Medium)
            RefTextField(phone, { phone = it }, "+852")
            if (!otpSent) {
                SecondaryButton("發送驗證碼", { otpSent = true; store.showToast("已發送示範驗證碼 000000") }, Modifier.fillMaxWidth())
            } else {
                Txt("示範驗證碼：000000", RefType.s12, RefColors.orangeInk, FontWeight.Bold)
                RefTextField(otp, { otp = it.filter { c -> c.isDigit() }.take(6) }, "6 位驗證碼")
                SecondaryButton("一鍵填入 000000", { otp = "000000" }, Modifier.fillMaxWidth(), height = 36.dp)
            }
        }

        Row(
            modifier = Modifier.fillMaxWidth().clip(RefShapes.r12).clickable { consent = !consent }.padding(8.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Txt(if (consent) "☑" else "□", RefType.s22, RefColors.orangeInk, FontWeight.Bold)
            Spacer(Modifier.width(8.dp))
            Txt("我已閱讀並同意服務條款及私隱政策", RefType.s13, RefColors.ink)
        }

        AaPrimaryButton("登入（示範）", {
            store.loggedIn.value = true
            store.setRole("parent", navigate = false)
            store.navigateRoot("/proto/home")
            store.showToast("歡迎返嚟 Agnes（示範登入成功）")
        }, enabled = consent)

        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            AaPrimaryButton("Apple（未開放）", {}, Modifier.weight(1f), enabled = false, solidColor = RefColors.textSecondary)
            AaPrimaryButton("Google（未開放）", {}, Modifier.weight(1f), enabled = false, solidColor = RefColors.textSecondary)
        }
        Txt("第三方登入僅作版面示範，唔會開啟外部認證。", RefType.s12, RefColors.textSecondary)
    }
}
