package com.aimeee.refui.screens

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.state.PureLogic
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun WishesScreen(viewParam: String?) {
    val store = LocalStore.current
    var mode by remember(viewParam) { mutableStateOf(if (viewParam == "form") 1 else 0) }
    var monthOnly by remember { mutableStateOf(true) }
    var sortTop by remember { mutableStateOf(true) }
    var hideBuilding by remember { mutableStateOf(false) }

    val shown = PureLogic.orderedWishes(
        list = store.wishesList.value,
        frozenOrder = store.frozenOrder.value,
        sortByVotes = sortTop,
        monthOnly = monthOnly
    ).filter { !(hideBuilding && it.status == "building") }

    val counts = linkedMapOf<String, Int>()
    for (key in RefColors.STATUS_LOOK.keys) {
        counts[key] = shown.count { it.status == key }
    }
    val totalCount = counts.values.sum()

    AimeeeScaffold(title = "改善意見", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SegmentedPills(listOf("意見看板", "提意見"), mode, { mode = it })
            SectionCard(padding = 14.dp, bg = RefColors.pageBgWarm) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Txt("你嘅意見，塑造 Aimeee", RefType.s20, RefColors.ink, FontWeight.Bold)
                        Txt("睇下大家想要嘅功能，撳支持等團隊知你嘅心聲。", RefType.s13, RefColors.textSecondary)
                    }
                    Image(
                        painter = painterResource(drawableRes("wishes_hero")),
                        contentDescription = null,
                        modifier = Modifier.size(84.dp),
                        contentScale = ContentScale.Fit
                    )
                }
            }

            if (mode == 0) {
                store.wishThanks.value?.let { thanks ->
                    SectionCard(bg = RefColors.successSoft, borderColor = RefColors.statusLive.ring) {
                        Txt("✓ 多謝你嘅意見！", RefType.s18, RefColors.successInk, FontWeight.Bold)
                        Txt("已收到你嘅「${thanks.title}」，而家喺看板最上方。", RefType.s13, RefColors.successInk)
                        SecondaryButton("再提一個意見", {
                            store.wishThanks.value = null
                            mode = 1
                        }, height = 40.dp)
                    }
                }

                SectionCard {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Txt("意見進度概況", RefType.s18, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f))
                        Txt("${if (monthOnly) "本月" else "全部"}・共 $totalCount 項", RefType.s12, RefColors.textSecondary)
                    }
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(16.dp)) {
                        Box(Modifier.size(140.dp), contentAlignment = Alignment.Center) {
                            Canvas(Modifier.size(140.dp)) {
                                val strokeW = 16.dp.toPx()
                                val inset = strokeW / 2f + 4.dp.toPx()
                                val arcSize = androidx.compose.ui.geometry.Size(size.width - inset * 2, size.height - inset * 2)
                                val topLeft = androidx.compose.ui.geometry.Offset(inset, inset)
                                val present = RefColors.STATUS_LOOK.keys.filter { (counts[it] ?: 0) > 0 }
                                if (totalCount == 0) {
                                    drawArc(RefColors.hairlineCool, 0f, 360f, false, topLeft, arcSize, style = Stroke(strokeW))
                                } else {
                                    val gapDeg = 4f
                                    val usable = 360f - gapDeg * present.size
                                    var startAngle = -90f
                                    present.forEach { key ->
                                        val frac = (counts[key] ?: 0).toFloat() / totalCount
                                        val sweep = (frac * 360f - gapDeg).coerceAtLeast(1f)
                                        drawArc(
                                            color = RefColors.STATUS_LOOK[key]!!.ring,
                                            startAngle = startAngle,
                                            sweepAngle = minOf(sweep, usable),
                                            useCenter = false,
                                            topLeft = topLeft,
                                            size = arcSize,
                                            style = Stroke(width = strokeW)
                                        )
                                        startAngle += (frac * 360f)
                                    }
                                }
                            }
                            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                                Txt("$totalCount", RefType.s28, RefColors.ink, FontWeight.Bold)
                                Txt("項意見", RefType.s11, RefColors.textSecondary)
                            }
                        }
                        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            RefColors.STATUS_LOOK.forEach { (key, look) ->
                                val c = counts[key] ?: 0
                                if (c > 0) {
                                    Row(
                                        modifier = Modifier.fillMaxWidth().clip(RefShapes.r12).background(look.soft).padding(horizontal = 10.dp, vertical = 6.dp),
                                        verticalAlignment = Alignment.CenterVertically
                                    ) {
                                        Box(Modifier.size(10.dp).clip(CircleShape).background(look.ring))
                                        Spacer(Modifier.width(8.dp))
                                        Txt(look.label, RefType.s13, look.ink, FontWeight.Medium, modifier = Modifier.weight(1f))
                                        Txt("$c", RefType.s13, look.ink, FontWeight.Bold)
                                    }
                                }
                            }
                        }
                    }
                    SecondaryButton("示範：${if (hideBuilding) "顯示" else "隱藏"}「決定做」狀態（測試藍色段）", { hideBuilding = !hideBuilding }, height = 34.dp)
                }

                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    PillChip(if (monthOnly) "本月 ✓" else "全部月份", monthOnly, { monthOnly = !monthOnly }, Modifier.weight(1f))
                    PillChip("最多支持", sortTop, { sortTop = true; store.frozenOrder.value = emptyList() }, Modifier.weight(1f))
                    PillChip("最新提出", !sortTop, { sortTop = false; store.frozenOrder.value = emptyList() }, Modifier.weight(1f))
                }

                Txt("共 ${shown.size} 則意見（重複支持會繼續累計，首次投票後排序凍結）", RefType.s12, RefColors.textSecondary)

                shown.forEach { w ->
                    val look = RefColors.STATUS_LOOK[w.status] ?: RefColors.statusCollecting
                    val voted = w.id in store.votedIds.value
                    SectionCard(padding = 14.dp, borderColor = RefColors.hairlineCool) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Box(Modifier.clip(RefShapes.r8).background(look.soft).padding(horizontal = 8.dp, vertical = 4.dp)) {
                                Txt(look.label, RefType.s11, look.ink, FontWeight.Medium)
                            }
                            Spacer(Modifier.width(6.dp))
                            Txt(if (w.kind == "new_feature") "新功能" else "功能改善", RefType.s11, RefColors.textSecondary)
                            if (w.eta.isNotBlank()) {
                                Spacer(Modifier.weight(1f))
                                Txt(w.eta, RefType.s11, RefColors.orangeInk)
                            }
                        }
                        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                            Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                                Txt(w.title, RefType.s16, RefColors.ink, FontWeight.Bold)
                                Txt(w.detail, RefType.s13, RefColors.textSecondary)
                            }
                            Column(
                                modifier = Modifier.width(90.dp).height(52.dp).clip(RefShapes.r16)
                                    .background(if (voted) RefColors.chipSelectedBg else RefColors.chipPlainBg)
                                    .androidBorder(voted)
                                    .clickableVote { store.voteWish(w.id) },
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.Center
                            ) {
                                Txt("▲ ${w.votes}", RefType.s13, if (voted) RefColors.chipSelectedText else RefColors.ink, FontWeight.Bold)
                                Txt(if (voted) "✓ 已支持" else "支持", RefType.s11, if (voted) RefColors.chipSelectedText else RefColors.textSecondary)
                            }
                        }
                    }
                }
            } else {
                SectionCard {
                    Txt("你嘅意見類型", RefType.s16, RefColors.ink, FontWeight.Bold)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        PillChip("新功能", store.draftKind.value == "new_feature", { store.draftKind.value = "new_feature" }, Modifier.weight(1f))
                        PillChip("功能改善", store.draftKind.value == "change", { store.draftKind.value = "change" }, Modifier.weight(1f))
                    }
                }
                SectionCard {
                    Txt("標題（最少 2 個字）", RefType.s14, RefColors.ink, FontWeight.Medium)
                    RefTextField(store.draftTitle.value, { store.draftTitle.value = it }, "例：希望可以自訂提醒鈴聲")
                    if (store.draftTitle.value.isNotEmpty() && store.draftTitle.value.trim().length < 2) {
                        Txt("標題最少要 2 個字先可以提交", RefType.s12, RefColors.danger)
                    }
                    Txt("詳細說明", RefType.s14, RefColors.ink, FontWeight.Medium)
                    RefTextField(store.draftDetail.value, { store.draftDetail.value = it }, "講多啲你嘅使用場景同想法（草稿會保留）", singleLine = false)
                }
                SectionCard {
                    Txt("署名方式", RefType.s14, RefColors.ink, FontWeight.Medium)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        PillChip("匿名", !store.draftNamed.value, { store.draftNamed.value = false }, Modifier.weight(1f))
                        PillChip("顯示暱稱", store.draftNamed.value, { store.draftNamed.value = true }, Modifier.weight(1f))
                    }
                    Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.privacyBoxBg).padding(12.dp)) {
                        Txt("意見會公開顯示喺看板，請唔好填寫電話、地址或身份證號碼等個人資料。提交後其他家長可以支持或留言。", RefType.s12, RefColors.textSecondary)
                    }
                    AaPrimaryButton("提交意見", {
                        if (store.addWish()) {
                            mode = 0
                        } else {
                            store.showToast("標題最少要 2 個字")
                        }
                    }, enabled = store.draftTitle.value.trim().length >= 2)
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}

private fun Modifier.androidBorder(voted: Boolean): Modifier =
    if (voted) this.border(androidx.compose.foundation.BorderStroke(1.dp, RefColors.chipSelectedBorder), RefShapes.r16)
    else this.border(androidx.compose.foundation.BorderStroke(1.dp, RefColors.chipPlainBorder), RefShapes.r16)

private fun Modifier.clickableVote(onClick: () -> Unit): Modifier =
    this.clickable(onClick = onClick)
