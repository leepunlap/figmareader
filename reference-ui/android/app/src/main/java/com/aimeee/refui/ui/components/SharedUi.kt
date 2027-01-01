package com.aimeee.refui.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.TextUnitType
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.i18n.Strings
import com.aimeee.refui.nav.Router
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*

@Composable
fun Txt(
    text: String,
    size: TextUnit = RefType.s14,
    color: Color = RefColors.ink,
    weight: FontWeight = FontWeight.Normal,
    modifier: Modifier = Modifier,
    align: TextAlign? = null,
    maxLines: Int = Int.MAX_VALUE,
    softWrap: Boolean = true,
    decoration: androidx.compose.ui.text.style.TextDecoration? = null
) {
    val delta = LocalFontDelta.current
    val fs = if (delta != TextUnit.Unspecified && delta.value != 0f) TextUnit(size.value + delta.value, TextUnitType.Sp) else size
    Text(
        text = text,
        fontSize = fs,
        color = color,
        fontWeight = weight,
        modifier = modifier,
        textAlign = align,
        maxLines = maxLines,
        overflow = TextOverflow.Ellipsis,
        softWrap = softWrap,
        style = androidx.compose.ui.text.TextStyle(textDecoration = decoration)
    )
}

@Composable
fun AimeeeScaffold(
    title: String = "",
    onBack: (() -> Unit)? = null,
    trailing: (@Composable RowScope.() -> Unit)? = null,
    showTopBar: Boolean = true,
    showHubButton: Boolean = false,
    homeButton: Boolean = false,
    ownFooter: (@Composable () -> Unit)? = null,
    background: Color = RefColors.pageBg,
    headerBackground: Color = RefColors.pageBg,
    overlay: @Composable BoxScope.() -> Unit = {},
    content: @Composable (Modifier) -> Unit
) {
    val store = LocalStore.current
    val isFamily = store.roleObj().isFamilyMode
    val showTabBar = ownFooter == null && Router.globalTabVisible(store.currentEntry.path, isFamily, false)

    Box(modifier = Modifier.fillMaxSize().background(background)) {
        Column(modifier = Modifier.fillMaxSize()) {
            if (showTopBar) {
                Column(modifier = Modifier.fillMaxWidth().background(headerBackground).statusBarsPadding()) {
                    Spacer(Modifier.height(8.dp))
                    TopBar(
                        title = title,
                        onBack = onBack,
                        trailing = trailing,
                        showHubButton = showHubButton,
                        homeButton = homeButton || (!showTabBar && onBack != null)
                    )
                    Spacer(Modifier.height(4.dp))
                }
            } else {
                Spacer(modifier = Modifier.fillMaxWidth().windowInsetsTopHeight(WindowInsets.statusBars).background(background))
            }

            Box(modifier = Modifier.weight(1f).fillMaxWidth()) {
                content(Modifier.fillMaxSize())
            }

            when {
                ownFooter != null -> {
                    Column(
                        modifier = Modifier.fillMaxWidth()
                            .shadow(4.dp, ambientColor = RefColors.shadowGrey, spotColor = RefColors.shadowGrey)
                            .background(RefColors.surfaceCard)
                    ) {
                        Box(modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 10.dp)) {
                            ownFooter()
                        }
                        Box(modifier = Modifier.fillMaxWidth().windowInsetsBottomHeight(WindowInsets.navigationBars).background(RefColors.surfaceCard))
                    }
                }
                showTabBar -> BottomTabBar5()
            }
        }
        overlay()
    }
}

@Composable
fun TopBar(
    title: String,
    onBack: (() -> Unit)? = null,
    trailing: (@Composable RowScope.() -> Unit)? = null,
    showHubButton: Boolean = false,
    homeButton: Boolean = false
) {
    val store = LocalStore.current
    Row(
        modifier = Modifier.fillMaxWidth().height(48.dp).padding(horizontal = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        if (onBack != null) {
            Box(
                modifier = Modifier.size(40.dp).clip(CircleShape).clickable(onClick = onBack),
                contentAlignment = Alignment.Center
            ) {
                Txt("‹", RefType.s28, RefColors.ink, FontWeight.Medium)
            }
        }
        Txt(title, RefType.s18, RefColors.ink, FontWeight.Bold, Modifier.weight(1f), maxLines = 1)
        if (showHubButton) {
            Box(
                modifier = Modifier.clip(RefShapes.pill).background(RefColors.surfaceCard)
                    .border(1.dp, RefColors.hairlineCool, RefShapes.pill)
                    .clickable { store.pushRoute("/proto/hub") }
                    .padding(horizontal = 12.dp, vertical = 6.dp)
            ) {
                Txt(Strings.t("hub.title", store.lang.value), RefType.s12, RefColors.orangeInk, FontWeight.Medium)
            }
        }
        if (homeButton) {
            Spacer(Modifier.width(8.dp))
            Box(
                modifier = Modifier.size(36.dp).clip(CircleShape).background(RefColors.peachActionBg)
                    .clickable { store.navigateRoot("/proto/home") },
                contentAlignment = Alignment.Center
            ) {
                Txt("⌂", RefType.s18, RefColors.orangeInk, FontWeight.Bold)
            }
        }
        if (trailing != null) {
            Spacer(Modifier.width(4.dp))
            trailing()
        }
    }
}

@Composable
fun BottomTabBar5() {
    val store = LocalStore.current
    val active = Router.activeFor(store.currentRoute)
    val lang = store.lang.value
    val tabsByKey = FakeData.tabs.associateBy { it.key }

    Column(modifier = Modifier.fillMaxWidth()) {
        Box(modifier = Modifier.fillMaxWidth().height(RefDim.mascotSize)) {
            Box(
                modifier = Modifier.fillMaxWidth().height(RefDim.barHeight)
                    .align(Alignment.BottomCenter)
                    .shadow(2.dp, ambientColor = RefColors.shadowGrey, spotColor = RefColors.shadowGrey)
                    .background(RefColors.surfaceCard)
            )
            Row(
                modifier = Modifier.fillMaxWidth().height(RefDim.barHeight)
                    .align(Alignment.BottomCenter)
                    .padding(horizontal = 16.dp),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                for (key in listOf("home", "discover")) {
                    val tab = tabsByKey[key] ?: continue
                    val selected = active == tab.key
                    val tint = if (selected) RefColors.tabBarActive else RefColors.tabBarInactive
                    Column(
                        modifier = Modifier.width(64.dp).fillMaxHeight()
                            .clickable { store.goTab(tab.route) },
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        TabIcon(tab.iconSymbol, tint, Modifier.size(RefDim.tabIconSize))
                        Txt(if (lang == com.aimeee.refui.i18n.Lang.en) tab.labelEn else tab.labelZh, RefType.s11, tint, if (selected) FontWeight.Bold else FontWeight.Normal)
                    }
                }
                Spacer(Modifier.width(64.dp))
                for (key in listOf("task", "me")) {
                    val tab = tabsByKey[key] ?: continue
                    val selected = active == tab.key
                    val tint = if (selected) RefColors.tabBarActive else RefColors.tabBarInactive
                    Column(
                        modifier = Modifier.width(64.dp).fillMaxHeight()
                            .clickable { store.goTab(tab.route) },
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        TabIcon(tab.iconSymbol, tint, Modifier.size(RefDim.tabIconSize))
                        Txt(if (lang == com.aimeee.refui.i18n.Lang.en) tab.labelEn else tab.labelZh, RefType.s11, tint, if (selected) FontWeight.Bold else FontWeight.Normal)
                    }
                }
            }
            Box(
                modifier = Modifier.size(RefDim.mascotSize).align(Alignment.TopCenter)
                    .clickable { store.pushRoute("/proto/chat/pick") },
                contentAlignment = Alignment.Center
            ) {
                Image(
                    painter = painterResource(drawableRes("eee_fab")),
                    contentDescription = "Aimeee AI 助手",
                    modifier = Modifier.size(RefDim.mascotSize),
                    contentScale = ContentScale.Fit
                )
            }
        }
        Box(modifier = Modifier.fillMaxWidth().windowInsetsBottomHeight(WindowInsets.navigationBars).background(RefColors.surfaceCard))
    }
}

@Composable
fun TabIcon(symbol: String, color: Color, modifier: Modifier = Modifier) {
    Canvas(modifier = modifier) {
        val u = size.minDimension / 24f
        val stroke = Stroke(width = 1.8f * u, cap = StrokeCap.Round, join = StrokeJoin.Round)
        val ox = (size.width - size.minDimension) / 2f
        fun pt(x: Float, y: Float) = Offset(ox + x * u, y * u)
        when (symbol) {
            "home" -> {
                val roof = Path().apply {
                    moveTo(pt(3.5f, 11f).x, pt(3.5f, 11f).y)
                    lineTo(pt(12f, 3.8f).x, pt(12f, 3.8f).y)
                    lineTo(pt(20.5f, 11f).x, pt(20.5f, 11f).y)
                }
                drawPath(roof, color, style = stroke)
                drawLine(color, pt(5.5f, 9.5f), pt(5.5f, 20f), stroke.width, StrokeCap.Round)
                drawLine(color, pt(18.5f, 9.5f), pt(18.5f, 20f), stroke.width, StrokeCap.Round)
                drawLine(color, pt(5f, 20f), pt(19f, 20f), stroke.width, StrokeCap.Round)
                drawRect(color, topLeft = pt(10f, 14.5f), size = Size(4f * u, 5.5f * u), style = stroke)
            }
            "compass" -> {
                drawCircle(color, 9f * u, center = pt(12f, 12f), style = stroke)
                val needle = Path().apply {
                    moveTo(pt(15.5f, 8.5f).x, pt(15.5f, 8.5f).y)
                    lineTo(pt(13.5f, 13.5f).x, pt(13.5f, 13.5f).y)
                    lineTo(pt(8.5f, 15.5f).x, pt(8.5f, 15.5f).y)
                    lineTo(pt(10.5f, 10.5f).x, pt(10.5f, 10.5f).y)
                    close()
                }
                drawPath(needle, color, style = stroke)
            }
            "box" -> {
                drawRoundRect(
                    color,
                    topLeft = pt(4f, 4.5f),
                    size = Size(16f * u, 15f * u),
                    cornerRadius = androidx.compose.ui.geometry.CornerRadius(3f * u),
                    style = stroke
                )
                drawLine(color, pt(8f, 9.5f), pt(16f, 9.5f), stroke.width, StrokeCap.Round)
                drawLine(color, pt(8f, 13.5f), pt(13f, 13.5f), stroke.width, StrokeCap.Round)
            }
            else -> {
                drawCircle(color, 9f * u, center = pt(12f, 12f), style = stroke)
                drawCircle(color, 1.1f * u, center = pt(9f, 10f))
                drawCircle(color, 1.1f * u, center = pt(15f, 10f))
                drawArc(
                    color = color,
                    startAngle = 20f,
                    sweepAngle = 140f,
                    useCenter = false,
                    topLeft = Offset(pt(7.5f, 11f).x, pt(7.5f, 11f).y),
                    size = Size(9f * u, 7f * u),
                    style = stroke
                )
            }
        }
    }
}

@Composable
fun LineDivider(color: Color = RefColors.hairlineCool, inset: Dp = 0.dp) {
    Box(modifier = Modifier.fillMaxWidth().padding(horizontal = inset).height(1.dp).background(color))
}

@Composable
fun DashedDivider() {
    Canvas(modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp).height(1.dp)) {
        drawLine(
            color = RefColors.dashedSoftPink,
            start = Offset(0f, 0f),
            end = Offset(size.width, 0f),
            strokeWidth = 1.dp.toPx(),
            pathEffect = PathEffect.dashPathEffect(floatArrayOf(6.dp.toPx(), 5.dp.toPx()))
        )
    }
}

@Composable
fun SectionCard(
    modifier: Modifier = Modifier,
    bg: Color = RefColors.surfaceCard,
    radiusShape: androidx.compose.ui.graphics.Shape = RefShapes.r20,
    borderColor: Color? = RefColors.hairlineCool,
    padding: Dp = RefDim.cardPad,
    horizontalAlignment: Alignment.Horizontal = Alignment.Start,
    onClick: (() -> Unit)? = null,
    content: @Composable ColumnScope.() -> Unit
) {
    val borderMod = if (borderColor != null) Modifier.border(1.dp, borderColor, radiusShape) else Modifier
    val clickMod = if (onClick != null) Modifier.clickable(onClick = onClick) else Modifier
    Column(
        modifier = modifier.fillMaxWidth().clip(radiusShape).background(bg).then(borderMod).then(clickMod).padding(padding),
        verticalArrangement = Arrangement.spacedBy(8.dp),
        horizontalAlignment = horizontalAlignment,
        content = content
    )
}

@Composable
fun PillChip(
    label: String,
    selected: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    height: Dp = 34.dp
) {
    val bg = if (selected) RefColors.chipSelectedBg else RefColors.chipPlainBg
    val border = if (selected) RefColors.chipSelectedBorder else RefColors.chipPlainBorder
    val ink = if (selected) RefColors.chipSelectedText else RefColors.ink
    Box(
        modifier = modifier.height(height).clip(RefShapes.pill).background(bg)
            .border(1.dp, border, RefShapes.pill).clickable(onClick = onClick)
            .padding(horizontal = 14.dp),
        contentAlignment = Alignment.Center
    ) {
        Txt(label, RefType.s13, ink, if (selected) FontWeight.Medium else FontWeight.Normal, maxLines = 1)
    }
}

@Composable
fun SegmentedPills(
    options: List<String>,
    selectedIndex: Int,
    onSelect: (Int) -> Unit,
    modifier: Modifier = Modifier,
    stripHeight: Dp = 48.dp
) {
    Row(
        modifier = modifier.fillMaxWidth().height(stripHeight).clip(RefShapes.r24)
            .background(RefColors.surfaceCard).border(1.dp, RefColors.hairlineCool, RefShapes.r24)
            .padding(horizontal = 8.dp, vertical = 8.dp),
        horizontalArrangement = Arrangement.spacedBy(4.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        options.forEachIndexed { idx, label ->
            val sel = idx == selectedIndex
            Box(
                modifier = Modifier.weight(1f).height(32.dp).clip(RefShapes.pill)
                    .background(if (sel) RefColors.selectedPillPeach else Color.Transparent)
                    .clickable { onSelect(idx) },
                contentAlignment = Alignment.Center
            ) {
                Txt(label, RefType.s13, if (sel) RefColors.peachActionText else RefColors.textSecondary, if (sel) FontWeight.Bold else FontWeight.Normal, maxLines = 1)
            }
        }
    }
}

@Composable
fun AaPrimaryButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    leadingIcon: String? = null,
    height: Dp = RefDim.ctaHeight,
    brush: Brush = aaCtaBrush,
    solidColor: Color? = null,
    radiusPill: Boolean = true
) {
    val shape = if (leadingIcon != null) RefShapes.r20 else if (radiusPill) RefShapes.pill else RefShapes.r16
    val bgMod = if (solidColor != null) Modifier.background(solidColor) else Modifier.background(brush)
    Box(
        modifier = modifier.fillMaxWidth().height(height)
            .alpha(if (enabled) 1f else 0.5f)
            .clip(shape)
            .then(bgMod)
            .then(if (enabled) Modifier.clickable(onClick = onClick) else Modifier)
            .padding(horizontal = 20.dp),
        contentAlignment = Alignment.Center
    ) {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
            if (leadingIcon != null) {
                Txt(leadingIcon, RefType.s16, RefColors.surfaceCard, FontWeight.Bold)
            }
            Txt(text, RefType.s16, RefColors.surfaceCard, FontWeight.Bold, maxLines = 2, align = TextAlign.Center)
        }
    }
}

@Composable
fun SecondaryButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    height: Dp = RefDim.ctaHeight
) {
    Box(
        modifier = modifier.height(height).clip(RefShapes.pill).background(RefColors.peachActionBg)
            .then(if (enabled) Modifier.clickable(onClick = onClick) else Modifier)
            .padding(horizontal = 18.dp),
        contentAlignment = Alignment.Center
    ) {
        Txt(text, RefType.s14, RefColors.peachActionText, FontWeight.Bold, maxLines = 1)
    }
}

@Composable
fun RefTextField(
    value: String,
    onValueChange: (String) -> Unit,
    placeholder: String,
    modifier: Modifier = Modifier,
    singleLine: Boolean = true,
    keyboardType: KeyboardType = KeyboardType.Text
) {
    OutlinedTextField(
        value = value,
        onValueChange = onValueChange,
        modifier = modifier.fillMaxWidth(),
        placeholder = { Txt(placeholder, RefType.s14, RefColors.textMuted) },
        singleLine = singleLine,
        shape = RefShapes.field,
        textStyle = androidx.compose.ui.text.TextStyle(fontSize = RefType.s14, color = RefColors.ink),
        keyboardOptions = KeyboardOptions(keyboardType = keyboardType),
        colors = OutlinedTextFieldDefaults.colors(
            focusedContainerColor = RefColors.surfaceCard,
            unfocusedContainerColor = RefColors.inputBg,
            focusedBorderColor = RefColors.chipSelectedBorder,
            unfocusedBorderColor = RefColors.chipPlainBorder
        )
    )
}

@Composable
fun SwitchRow(label: String, checked: Boolean, onToggle: (Boolean) -> Unit, sub: String? = null) {
    Row(
        modifier = Modifier.fillMaxWidth().padding(vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Column(modifier = Modifier.weight(1f)) {
            Txt(label, RefType.s14, RefColors.ink, FontWeight.Medium)
            if (sub != null) Txt(sub, RefType.s12, RefColors.textSecondary)
        }
        Switch(
            checked = checked,
            onCheckedChange = onToggle,
            colors = SwitchDefaults.colors(checkedTrackColor = RefColors.ctaStart)
        )
    }
}

@Composable
fun StatusBadge(text: String, bg: Color = RefColors.successSoft, ink: Color = RefColors.successInk) {
    Box(
        modifier = Modifier.clip(RefShapes.r8).background(bg).padding(horizontal = 8.dp, vertical = 4.dp),
        contentAlignment = Alignment.Center
    ) {
        Txt(text, RefType.s11, ink, FontWeight.Medium)
    }
}

@Composable
fun AvatarDisc(label: String, bg: Color = RefColors.chipSelectedBg, size: Dp = 40.dp, onClick: (() -> Unit)? = null) {
    Box(
        modifier = Modifier.size(size).clip(CircleShape).background(bg)
            .then(if (onClick != null) Modifier.clickable(onClick = onClick) else Modifier),
        contentAlignment = Alignment.Center
    ) {
        Txt(label.take(1), RefType.s16, RefColors.orangeInk, FontWeight.Bold)
    }
}

@Composable
fun MenuLinkRow(label: String, onClick: () -> Unit, sub: String? = null, trailingText: String? = null, iconText: String? = null) {
    Row(
        modifier = Modifier.fillMaxWidth().clickable(onClick = onClick).padding(horizontal = 16.dp, vertical = 16.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        if (iconText != null) {
            AvatarDisc(iconText, RefColors.peachSoft, 34.dp)
            Spacer(Modifier.width(12.dp))
        }
        Column(modifier = Modifier.weight(1f)) {
            Txt(label, RefType.s14, RefColors.ink, FontWeight.Medium)
            if (sub != null) Txt(sub, RefType.s12, RefColors.textSecondary)
        }
        if (trailingText != null) {
            Txt(trailingText, RefType.s13, RefColors.textSecondary)
            Spacer(Modifier.width(4.dp))
        }
        Txt("›", RefType.s18, RefColors.textSecondary)
    }
}

@Composable
fun SheetOverlay(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    Box(modifier = Modifier.fillMaxSize()) {
        Box(
            modifier = Modifier.fillMaxSize().background(Color.Black.copy(alpha = 0.45f))
                .clickable(onClick = onDismiss)
        )
        Surface(
            modifier = Modifier.align(Alignment.BottomCenter).fillMaxWidth(),
            shape = RefShapes.sheetTop,
            color = RefColors.surfaceCard,
            tonalElevation = 0.dp
        ) {
            Column(
                modifier = Modifier.fillMaxWidth()
                    .verticalScroll(rememberScrollState())
                    .navigationBarsPadding()
                    .imePadding()
                    .padding(horizontal = 20.dp)
                    .padding(top = 20.dp, bottom = 22.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
                content = content
            )
        }
    }
}

@Composable
fun CenterOverlay(onDismiss: (() -> Unit)? = null, content: @Composable ColumnScope.() -> Unit) {
    Box(
        modifier = Modifier.fillMaxSize().background(Color.Black.copy(alpha = 0.45f))
            .then(if (onDismiss != null) Modifier.clickable(onClick = onDismiss) else Modifier),
        contentAlignment = Alignment.Center
    ) {
        Surface(
            modifier = Modifier.fillMaxWidth().padding(horizontal = 28.dp),
            shape = RefShapes.r24,
            color = RefColors.surfaceCard,
            tonalElevation = 0.dp
        ) {
            Column(
                modifier = Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp),
                content = content
            )
        }
    }
}

@Composable
fun EmptyStateCard(title: String, sub: String, actionLabel: String? = null, onAction: (() -> Unit)? = null, showMascot: Boolean = false) {
    SectionCard(horizontalAlignment = Alignment.CenterHorizontally, padding = 24.dp) {
        if (showMascot) {
            Image(
                painter = painterResource(drawableRes("eee_fab")),
                contentDescription = null,
                modifier = Modifier.size(72.dp)
            )
        }
        Txt(title, RefType.s16, RefColors.ink, FontWeight.Bold, align = TextAlign.Center)
        Txt(sub, RefType.s13, RefColors.textSecondary, align = TextAlign.Center)
        if (actionLabel != null && onAction != null) {
            Spacer(Modifier.height(4.dp))
            SecondaryButton(actionLabel, onAction)
        }
    }
}

@Composable
fun SectionTitle(text: String, trailing: (@Composable RowScope.() -> Unit)? = null) {
    Row(modifier = Modifier.fillMaxWidth().padding(top = 4.dp), verticalAlignment = Alignment.CenterVertically) {
        Txt(text, RefType.s18, RefColors.ink, FontWeight.Bold, Modifier.weight(1f))
        if (trailing != null) trailing()
    }
}

@Composable
fun QrCanvas(seed: String, active: Boolean, modifier: Modifier = Modifier) {
    val cells: List<Boolean> = androidx.compose.runtime.remember(seed) { rememberQrCells(seed) }
    Canvas(modifier = modifier.aspectRatio(1f).clip(RefShapes.r12).background(RefColors.surfaceCard)) {
        val n = 21
        val cell = size.width / n
        for (r in 0 until n) {
            for (c in 0 until n) {
                val inFinder = (r < 7 && c < 7) || (r < 7 && c >= n - 7) || (r >= n - 7 && c < 7)
                val on = if (inFinder) {
                    val fr = if (r < 7) r else r - (n - 7)
                    val fc = if (c < 7) c else c - (n - 7)
                    fr == 0 || fr == 6 || fc == 0 || fc == 6 || (fr in 2..4 && fc in 2..4)
                } else {
                    cells[r * n + c]
                }
                if (on) {
                    drawRect(
                        color = if (active) RefColors.qrInk else RefColors.qrMuted,
                        topLeft = Offset(c * cell + 0.5f, r * cell + 0.5f),
                        size = Size(cell - 1f, cell - 1f)
                    )
                }
            }
        }
    }
}

private fun rememberQrCells(seed: String): List<Boolean> {
    val rng = java.util.Random(seed.hashCode().toLong())
    return List(21 * 21) { rng.nextInt(100) < 44 }
}
