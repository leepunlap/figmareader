package com.aimeee.refui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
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
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.state.PureLogic
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun TasksMarketScreen() {
    val store = LocalStore.current
    val pack = FakeData.taskPack
    AimeeeScaffold(title = "任務", onBack = null, showHubButton = true) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
            SectionCard(bg = RefColors.lavenderSoft, borderColor = null, padding = 20.dp) {
                Txt("親子小任務・每日 5 分鐘", RefType.s14, RefColors.scriptPurple, FontWeight.Bold)
                Txt("陪小朋友玩住學，累積每日小成長", RefType.s22, RefColors.ink, FontWeight.Bold)
                Txt("完成每日小遊戲後記低進度，慢慢解鎖第 2 至第 7 天。", RefType.s13, RefColors.textSecondary)
            }
            SectionCard(onClick = { store.pushRoute("/proto/tasks/pack") }) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(Modifier.clip(RefShapes.r8).background(RefColors.surfaceCard).padding(horizontal = 10.dp, vertical = 5.dp)) {
                        Txt(pack.ageLabel, RefType.s12, RefColors.orangeInk, FontWeight.Bold)
                    }
                    Spacer(Modifier.weight(1f))
                    Txt("共 ${pack.totalDays} 天", RefType.s12, RefColors.textSecondary)
                }
                Txt(pack.title, RefType.s20, RefColors.ink, FontWeight.Bold)
                Txt("今日進度：${store.completedTaskDays.value} / ${pack.totalDays} 天已完成", RefType.s13, RefColors.textSecondary)
            }
            AaPrimaryButton("開啟任務包", { store.pushRoute("/proto/tasks/pack") })
            SecondaryButton("我的任務包 ›", { store.pushRoute("/proto/tasks/mine") }, Modifier.fillMaxWidth())
            Spacer(Modifier.height(16.dp))
        }
    }
}

@Composable
fun MyTasksScreen() {
    val store = LocalStore.current
    val pack = FakeData.taskPack
    val done = store.completedTaskDays.value
    AimeeeScaffold(title = "我的任務包", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard {
                Txt(pack.title, RefType.s20, RefColors.ink, FontWeight.Bold)
                Row {
                    Box(Modifier.clip(RefShapes.r8).background(RefColors.peachSoft).padding(horizontal = 8.dp, vertical = 4.dp)) {
                        Txt(pack.ageLabel, RefType.s12, RefColors.orangeInk)
                    }
                }
                Txt("目前進度 $done/${pack.totalDays} 天", RefType.s14, RefColors.textSecondary)
                Box(Modifier.fillMaxWidth().height(8.dp).clip(RefShapes.pill).background(RefColors.progressTrack)) {
                    Box(Modifier.fillMaxWidth(done.toFloat() / pack.totalDays).fillMaxHeight().background(aaCtaBrush))
                }
            }
            AaPrimaryButton(if (done < pack.totalDays) "繼續第 ${done + 1} 天" else "重溫第 7 天", {
                store.pushRoute("/proto/tasks/day/${if (done < pack.totalDays) done + 1 else pack.totalDays}")
            })
            SecondaryButton("查看任務包大綱", { store.pushRoute("/proto/tasks/pack") }, Modifier.fillMaxWidth())
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun PackLandingScreen() {
    val store = LocalStore.current
    val pack = FakeData.taskPack
    val done = store.completedTaskDays.value

    AimeeeScaffold(title = "任務包詳情", onBack = { store.popRoute() }) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
            SectionCard(bg = RefColors.pageBgWarm, padding = 20.dp) {
                Box(Modifier.clip(RefShapes.r8).background(RefColors.surfaceCard).padding(horizontal = 10.dp, vertical = 6.dp)) {
                    Txt(pack.ageLabel, RefType.s13, RefColors.orangeInk, FontWeight.Bold)
                }
                Txt(pack.title, RefType.s28, RefColors.ink, FontWeight.Bold)
                pack.outcomesHeading?.let { heading ->
                    Txt(heading, RefType.s14, RefColors.textSecondary)
                }
                Txt("目前進度 $done / ${pack.totalDays} 天", RefType.s14, RefColors.textSecondary, FontWeight.Medium)
                Box(Modifier.fillMaxWidth().height(8.dp).clip(RefShapes.pill).background(RefColors.progressTrack)) {
                    Box(Modifier.fillMaxWidth(done.toFloat() / pack.totalDays).fillMaxHeight().background(aaCtaBrush))
                }
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    SecondaryButton("示範：重設進度", { store.completedTaskDays.value = 0 }, height = 34.dp)
                    SecondaryButton("示範：完成首日", { store.completedTaskDays.value = 1 }, height = 34.dp)
                }
            }
            SectionTitle("7 天任務階梯")
            pack.days.forEach { d ->
                val isDone = d.day <= done
                val unlocked = PureLogic.isDayUnlocked(d.day, done, pack.totalDays)
                SectionCard(
                    bg = if (unlocked) RefColors.surfaceCard else RefColors.peachSoft,
                    onClick = {
                        if (unlocked) store.pushRoute("/proto/tasks/day/${d.day}")
                        else store.showToast("完成第 ${d.day - 1} 天後就會解鎖第 ${d.day} 天")
                    }
                ) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Box(
                            modifier = Modifier.size(40.dp).clip(CircleShape)
                                .background(if (isDone) RefColors.successSoft else if (unlocked) RefColors.chipSelectedBg else RefColors.inputBg),
                            contentAlignment = Alignment.Center
                        ) {
                            Txt(if (isDone) "✓" else "${d.day}", RefType.s16, if (isDone) RefColors.successInk else RefColors.orangeInk, FontWeight.Bold)
                        }
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Txt("第 ${d.day} 天・${d.title}", RefType.s16, if (unlocked) RefColors.ink else RefColors.textSecondary, FontWeight.Bold)
                            Txt("${d.durationLabel}・${d.needLabel}", RefType.s12, RefColors.textSecondary)
                        }
                        StatusBadge(
                            if (isDone) "已完成" else if (unlocked) "開始 ›" else "未解鎖",
                            if (isDone) RefColors.successSoft else if (unlocked) RefColors.chipSelectedBg else RefColors.inputBg,
                            if (isDone) RefColors.successInk else if (unlocked) RefColors.chipSelectedText else RefColors.textSecondary
                        )
                    }
                }
            }
            Spacer(Modifier.height(12.dp))
        }
    }
}

@Composable
fun TaskDayScreen(dayNum: Int) {
    val store = LocalStore.current
    val pack = FakeData.taskPack
    val done = store.completedTaskDays.value
    val dayItem = pack.days.firstOrNull { it.day == dayNum } ?: pack.days.first()
    val unlocked = PureLogic.isDayUnlocked(dayItem.day, done, pack.totalDays)
    val reactionIdx = store.taskReactions.value[dayItem.day to 0]
    val reluctant = dayItem.day in store.reluctantOpen.value

    AimeeeScaffold(
        title = "第 ${dayItem.day} 天",
        onBack = { store.popRoute() },
        ownFooter = {
            AaPrimaryButton(if (done >= dayItem.day) "重溫完成並查看進度" else "完成第 ${dayItem.day} 天任務", {
                store.completeDay(dayItem.day)
                store.pushRoute("/proto/tasks/day/${dayItem.day}/done")
            }, enabled = unlocked)
        }
    ) { mod ->
        if (!unlocked) {
            Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                EmptyStateCard("呢一日仲未解鎖", "完成前面嘅日子就可以解鎖第 ${dayItem.day} 天。", "去任務階梯", { store.navigateRoot("/proto/tasks/pack") })
            }
        } else {
            Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
                SectionCard {
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        StatusBadge("Day ${dayItem.day} / ${pack.totalDays}", RefColors.chipSelectedBg, RefColors.chipSelectedText)
                        StatusBadge(dayItem.durationLabel, RefColors.lavenderSoft, RefColors.scriptPurple)
                    }
                    Txt(dayItem.title, RefType.s22, RefColors.ink, FontWeight.Bold)
                    Txt("道具：${dayItem.needLabel}", RefType.s13, RefColors.textSecondary)
                }
                SectionCard(bg = RefColors.lavenderSoft, borderColor = null) {
                    Txt("家長可以咁樣講", RefType.s12, RefColors.scriptPurple, FontWeight.Bold)
                    Txt("「${dayItem.script}」", RefType.s16, RefColors.ink, FontWeight.Medium)
                }
                SectionTitle("遊戲步驟")
                dayItem.steps.forEachIndexed { idx, step ->
                    SectionCard {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Box(Modifier.size(28.dp).clip(CircleShape).background(RefColors.peachActionBg), contentAlignment = Alignment.Center) {
                                Txt("${idx + 1}", RefType.s14, RefColors.peachActionText, FontWeight.Bold)
                            }
                            Spacer(Modifier.width(10.dp))
                            Txt(step.heading, RefType.s16, RefColors.ink, FontWeight.Bold)
                        }
                        Txt(step.body, RefType.s14, RefColors.textSecondary)
                    }
                }
                SectionCard {
                    Txt("小朋友今日嘅反應", RefType.s16, RefColors.ink, FontWeight.Bold)
                    Txt("揀一個最接近嘅反應，睇吓可以點樣回應：", RefType.s12, RefColors.textSecondary)
                    dayItem.reactions.forEachIndexed { idx, label ->
                        PillChip(label, reactionIdx == idx, {
                            store.taskReactions.value = store.taskReactions.value + ((dayItem.day to 0) to idx)
                        }, Modifier.fillMaxWidth(), height = 38.dp)
                    }
                    reactionIdx?.let { ri ->
                        dayItem.responses.getOrNull(ri)?.let { resp ->
                            Box(Modifier.fillMaxWidth().clip(RefShapes.r16).background(RefColors.lavenderSoft).padding(14.dp)) {
                                Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                                    Txt("回應建議", RefType.s12, RefColors.scriptPurple, FontWeight.Bold)
                                    Txt(resp, RefType.s14, RefColors.ink)
                                }
                            }
                        }
                    }
                    Spacer(Modifier.height(4.dp))
                    PillChip(if (reluctant) "收起「孩子還不想做？」" else "孩子還不想做？", reluctant, {
                        store.reluctantOpen.value = if (reluctant) store.reluctantOpen.value - dayItem.day else store.reluctantOpen.value + dayItem.day
                    })
                    if (reluctant) {
                        Box(Modifier.fillMaxWidth().clip(RefShapes.r12).background(RefColors.peachSoft).padding(12.dp)) {
                            Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                                Txt("溫和提示", RefType.s12, RefColors.orangeInk, FontWeight.Bold)
                                val customRefusal = dayItem.refusal?.trim().orEmpty()
                                Txt(if (customRefusal.isNotEmpty()) customRefusal else "唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。", RefType.s14, RefColors.ink)
                            }
                        }
                    }
                }
                Spacer(Modifier.height(12.dp))
            }
        }
    }
}

@Composable
fun TaskDayDoneScreen(dayNum: Int) {
    val store = LocalStore.current
    val total = FakeData.taskPack.totalDays
    val n = store.completedTaskDays.value

    AimeeeScaffold(title = "任務完成", onBack = null) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
            SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 28.dp) {
                Box(Modifier.size(80.dp).clip(CircleShape).background(RefColors.successSoft), contentAlignment = Alignment.Center) {
                    Txt("✓", RefType.s34, RefColors.successInk, FontWeight.Bold)
                }
                Txt("第 $dayNum 天完成！", RefType.s28, RefColors.ink, FontWeight.Bold)
                Txt("多謝你今日抽時間陪小朋友一齊玩，好棒！", RefType.s14, RefColors.textSecondary)
            }
            SectionCard {
                Row { Txt("目前進度 $n/$total", RefType.s16, RefColors.ink, FontWeight.Bold, modifier = Modifier.weight(1f)); Txt("$n/$total", RefType.s16, RefColors.orangeInk, FontWeight.Bold) }
                Box(Modifier.fillMaxWidth().height(10.dp).clip(RefShapes.pill).background(RefColors.progressTrack)) {
                    Box(Modifier.fillMaxWidth(n.toFloat() / total).fillMaxHeight().background(aaCtaBrush))
                }
            }
            AaPrimaryButton(PureLogic.nextDayCtaLabel(n, total), {
                if (n < total) store.pushRoute("/proto/tasks/day/${n + 1}") else store.navigateRoot("/proto/tasks/pack")
            })
            SecondaryButton("返回任務包", { store.navigateRoot("/proto/tasks/pack") }, Modifier.fillMaxWidth())
            SecondaryButton("回到首頁", { store.navigateRoot("/proto/home") }, Modifier.fillMaxWidth())
        }
    }
}
