package com.aimeee.refui.ui

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

data class StatusLook(val label: String, val ring: Color, val soft: Color, val ink: Color)

object RefColors {
    val pageBg = Color(0xFFFFF8F4)
    val pageBgWarm = Color(0xFFFFF9F5)
    val surfaceCard = Color(0xFFFFFFFF)
    val brandCoral = Color(0xFFFF6666)
    val brandOrange = Color(0xFFFE884A)
    val brandOrangeAlt = Color(0xFFFE874B)
    val brandPurple = Color(0xFF895AB7)
    val ctaStart = Color(0xFFE0533A)
    val ctaEnd = Color(0xFFD9542B)
    val accentText = Color(0xFFB7581F)
    val orangeInk = Color(0xFFB7581F)
    val wishesPicked = Color(0xFF963C14)
    val tabBarActive = Color(0xFFC15618)
    val tabBarInactive = Color(0xFF8A8F99)
    val ink = Color(0xFF241E2B)
    val textPrimary = ink
    val textSecondary = Color(0xFF737373)
    val textMuted = Color(0xFF6F87A4)
    val danger = Color(0xFFC83F55)
    val hairline = Color(0xFFF3E3E0)
    val hairlineCool = Color(0xFFEBEBF0)
    val dashedSoftPink = Color(0xFFFFE9EB)

    val chipSelectedBg = Color(0xFFFFEFE5)
    val chipSelectedBorder = Color(0xFFE88551)
    val chipSelectedText = Color(0xFF963C14)
    val chipPlainBorder = Color(0xFFE6E3E8)
    val chipPlainBg = Color(0xFFFFFFFF)
    val peachSoft = Color(0xFFFCF5EF)
    val peachActionBg = Color(0xFFFFEBDE)
    val peachActionText = Color(0xFF943A12)

    val statusCollecting = StatusLook("待整理", Color(0xFFEF7843), Color(0xFFFFEFE5), Color(0xFF8A3D1D))
    val statusPlanned = StatusLook("評估中", Color(0xFFE1AC43), Color(0xFFFFF7E2), Color(0xFF5F4A12))
    val statusBuilding = StatusLook("決定做", Color(0xFF5B86D6), Color(0xFFEAF1FF), Color(0xFF274A86))
    val statusLive = StatusLook("已推出", Color(0xFF68A077), Color(0xFFEBF6EC), Color(0xFF2E6B43))
    val STATUS_LOOK: Map<String, StatusLook> = linkedMapOf(
        "collecting" to statusCollecting,
        "planned" to statusPlanned,
        "building" to statusBuilding,
        "live" to statusLive
    )

    val successSoft = Color(0xFFE6F4EA)
    val successInk = Color(0xFF275C37)
    val joinedBg = Color(0xFFEAF6EC)
    val joinedInk = Color(0xFF2A5E3A)
    val selectedPillPeach = Color(0xFFFFE8DA)
    val sisChipBorder = Color(0xFFEE8D5E)
    val dateBlobPeach = Color(0xFFFFEDE2)
    val eventBarOrange = Color(0xFFEF9666)
    val eventBarGreen = Color(0xFF6EA57A)
    val lavenderSoft = Color(0xFFF5EFFF)
    val progressTrack = Color(0xFFE9DFF2)
    val scriptPurple = Color(0xFF7D5A94)
    val inputBg = Color(0xFFF7F7F8)
    val privacyBoxBg = Color(0xFFFFF5ED)
    val meWarmBorder = Color(0xFFFFD6A8)

    val meBandTop = Color(0xFFFFF6D1)
    val meBandBottom = Color(0xFFFFE6D8)
    val meTitleBrown = Color(0xFFAA430D)
    val meReportTop = Color(0xFFFF6666)
    val meReportBottom = Color(0xFFFF884A)
    val meContactTop = Color(0xFFFFF6D1)
    val meContactBottom = Color(0xFFD3FFE4)
    val whatsappGreen = Color(0xFF1F8A36)
    val whatsappBright = Color(0xFF3AC34C)
    val vipGradTop = Color(0xFFFFECCC)
    val vipBannerTop = Color(0xFFFFECE2)
    val warningBg = Color(0xFFFFF0D6)
    val warningText = Color(0xFF8A5A12)
    val softMint = Color(0xFFE9F7EF)
    val skySoft = Color(0xFFEAF3FF)
    val savingsPeach = Color(0xFFFFE5C9)
    val qrInk = Color(0xFF241E2B)
    val qrMuted = Color(0xFFD8D8DE)
    val shadowGrey = Color(0x14000000)
}

val aaCtaBrush: Brush = Brush.linearGradient(
    colors = listOf(RefColors.ctaStart, RefColors.ctaEnd)
)

val meBandBrush: Brush = Brush.verticalGradient(listOf(RefColors.meBandTop, RefColors.meBandBottom))
val meReportBrush: Brush = Brush.linearGradient(listOf(RefColors.meReportTop, RefColors.meReportBottom))
val meContactBrush: Brush = Brush.linearGradient(listOf(RefColors.meContactTop, RefColors.meContactBottom))
val vipBannerBrush: Brush = Brush.linearGradient(listOf(RefColors.vipBannerTop, RefColors.surfaceCard))
val peachBandBrush: Brush = Brush.linearGradient(listOf(RefColors.brandCoral, RefColors.brandOrange))

object RefShapes {
    val r8: Shape = RoundedCornerShape(8.dp)
    val r12: Shape = RoundedCornerShape(12.dp)
    val r16: Shape = RoundedCornerShape(16.dp)
    val r20: Shape = RoundedCornerShape(20.dp)
    val r24: Shape = RoundedCornerShape(24.dp)
    val r28: Shape = RoundedCornerShape(28.dp)
    val r32: Shape = RoundedCornerShape(32.dp)
    val pill: Shape = RoundedCornerShape(percent = 50)
    val card: Shape = r20
    val groupCard: Shape = r24
    val field: Shape = r20
    val sheetShoulder: Shape = r28
    val sheetTop: Shape = RoundedCornerShape(topStart = 24.dp, topEnd = 24.dp)
}

object RefType {
    val s11 = 11.sp
    val s12 = 12.sp
    val s13 = 13.sp
    val s14 = 14.sp
    val s16 = 16.sp
    val s18 = 18.sp
    val s20 = 20.sp
    val s22 = 22.sp
    val s28 = 28.sp
    val s30 = 30.sp
    val s34 = 34.sp
    val grandparentDelta = 4.sp
}

object RefDim {
    val gutter = 16.dp
    val meGutter = 20.dp
    val barHeight = 56.dp
    val mascotSize = 88.dp
    val tabIconSize = 24.dp
    val ctaHeight = 46.dp
    val fieldHeight = 48.dp
    val cardPad = 16.dp
    val smallPad = 12.dp
}

val LocalFontDelta = staticCompositionLocalOf<TextUnit> { TextUnit.Unspecified }

@Composable
fun AimeeeTheme(content: @Composable () -> Unit) {
    val scheme = lightColorScheme(
        primary = RefColors.ctaStart,
        onPrimary = RefColors.surfaceCard,
        secondary = RefColors.brandOrange,
        background = RefColors.pageBg,
        onBackground = RefColors.ink,
        surface = RefColors.surfaceCard,
        onSurface = RefColors.ink,
        error = RefColors.danger
    )
    MaterialTheme(colorScheme = scheme, content = content)
}
