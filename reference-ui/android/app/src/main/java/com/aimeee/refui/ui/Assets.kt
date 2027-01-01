package com.aimeee.refui.ui

import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import com.aimeee.refui.R

fun drawableRes(stem: String): Int = when (stem) {
    "icon_org" -> R.drawable.icon_org
    "icon_course" -> R.drawable.icon_course
    "icon_event" -> R.drawable.icon_event
    "icon_parenting" -> R.drawable.icon_parenting
    "icon_helper_schedule" -> R.drawable.icon_helper_schedule
    "icon_contest" -> R.drawable.icon_contest
    "icon_expert" -> R.drawable.icon_expert
    "icon_school" -> R.drawable.icon_school
    "icon_test" -> R.drawable.icon_test
    "icon_video" -> R.drawable.icon_video
    "icon_employment" -> R.drawable.icon_employment
    "icon_travel" -> R.drawable.icon_travel
    "icon_tools" -> R.drawable.icon_tools
    "icon_admissions" -> R.drawable.icon_admissions
    "icon_gala" -> R.drawable.icon_gala
    "icon_wishes" -> R.drawable.icon_wishes
    "eee_fab" -> R.drawable.eee_fab
    "me_hero" -> R.drawable.me_hero
    "me_report" -> R.drawable.me_report
    "me_contact" -> R.drawable.me_contact
    "wishes_hero" -> R.drawable.wishes_hero
    "vip_art" -> R.drawable.vip_art
    "reward_card_art" -> R.drawable.reward_card_art
    "bank_card_art" -> R.drawable.bank_card_art
    else -> R.drawable.icon_course
}

@Composable
fun avatarTint(kind: String): Color = when (kind) {
    "coral" -> RefColors.chipSelectedBg
    "lavender" -> RefColors.lavenderSoft
    "mint" -> RefColors.softMint
    "sky" -> RefColors.skySoft
    else -> RefColors.peachSoft
}

fun districtLabel(district: String): String = when (district) {
    "central_and_western" -> "中西區"
    "wan_chai" -> "灣仔區"
    "kowloon_city" -> "九龍城區"
    "eastern" -> "東區"
    "southern" -> "南區"
    "yau_tsim_mong" -> "油尖旺區"
    else -> district
}
