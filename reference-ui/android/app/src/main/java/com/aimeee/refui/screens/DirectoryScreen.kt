package com.aimeee.refui.screens

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.i18n.Lang
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.*
import com.aimeee.refui.ui.components.*

@Composable
fun DirectoryScreen() {
    val store = LocalStore.current
    val lang = store.lang.value

    val groups: List<Triple<String, String, List<Triple<String, String, String>>>> = listOf(
        Triple("首頁與導航", "Home & chrome", listOf(
            Triple("首頁 Home", "/proto/home", "16 模組分頁泡泡 + VIP + 每週計畫"),
            Triple("搜尋 Search", "/proto/search", "即時篩選課程、活動、學校"),
            Triple("全部日曆 Calendar", "/proto/calendar", "2027年1月月曆 + 新增日程"),
            Triple("消息通知 Notifications", "/proto/notifications", "activeFor = none")
        )),
        Triple("探索：課程 / 活動 / 比賽 / 學校", "Discover", listOf(
            Triple("課程總覽", "/proto/courses", "課程分頁 + 中西區篩選"),
            Triple("機構總覽", "/proto/courses?tab=org", "?tab=org deep link"),
            Triple("課程詳情 1:1583", "/proto/courses/course/cs1", "價格 Hero + 課表 + 立即預約"),
            Triple("機構詳情", "/proto/courses/org/org1", "機構資訊與旗下課程"),
            Triple("課程比較", "/proto/courses/compare", "雙課程欄位比較"),
            Triple("活動列表", "/proto/play/activities", "時間 / 分類 / 自選 / 排序 4 篩選"),
            Triple("活動詳情（可報名）", "/proto/play/ac1", "DetailFooter 報名 CTA"),
            Triple("活動詳情（不可報名）", "/proto/play/ac3", "isRegisterable=false"),
            Triple("比賽列表", "/proto/matches", "分類 + 排序 + 節假日 sheet"),
            Triple("比賽詳情（開放）", "/proto/matches/m1?state=open", "DetailFooter 報名"),
            Triple("比賽詳情（已結束）", "/proto/matches/m4?state=ended", "報名已結束狀態"),
            Triple("學校列表", "/proto/schools", "階段 / 地區 / 校網前提條件"),
            Triple("學校詳情", "/proto/schools/sc1", "學校資料"),
            Triple("我的比賽/活動", "/proto/matches/mine", "5 狀態分頁"),
            Triple("訂單票券", "/proto/matches/orders/ord1", "QR + 待使用/已核銷/已過期預覽"),
            Triple("證書列表", "/proto/matches/mine/certs", "領取證書互動")
        )),
        Triple("改善意見（心願單）", "Wishes", listOf(
            Triple("改善意見看板", "/proto/wishes", "4 色環圖 + 投票凍結排序 + 底部 TabBar"),
            Triple("我要提意見表單", "/proto/wishes?view=form", "草稿跨切換保留 + Thanks 卡")
        )),
        Triple("任務包", "Tasks", listOf(
            Triple("任務市場 / 入口", "/proto/tasks", "L1 任務包入口"),
            Triple("我的任務包", "/proto/tasks/mine", "已加入任務進度"),
            Triple("任務包詳情 (L1)", "/proto/tasks/pack", "18–24個月 holder、outcomes null 隱藏"),
            Triple("第 1 天詳情", "/proto/tasks/day/1", "反應 chips + 回應面板 + 完成")
        )),
        Triple("我的與家庭", "Me", listOf(
            Triple("我的 Me", "/proto/me", "me.svg 比例 + 會員權益 + 11 選單"),
            Triple("個人資料", "/proto/me/profile", "編輯名稱"),
            Triple("設定", "/proto/me/settings", "外觀 / 通知 / 私隱 / 語言"),
            Triple("通知設定", "/proto/me/settings/notifications", "開關狀態保存"),
            Triple("私隱設定", "/proto/me/settings/privacy", "本地匯出預覽 + 註銷申請"),
            Triple("語言設定", "/proto/me/language", "zh-HK / en"),
            Triple("我的收藏", "/proto/me/favorites", "移除收藏 + 已失效預覽"),
            Triple("家庭成員", "/proto/home/family-members", "家庭成員名冊"),
            Triple("邀請家人", "/proto/me/family/invite", "產生本地假邀請連結"),
            Triple("好友邀請 (米星)", "/proto/invite", "邀請碼 DEMO88"),
            Triple("邀請紀錄", "/proto/invite/records", "邀請紀錄列表"),
            Triple("我的文件", "/proto/me/documents", "新增文件 sheet"),
            Triple("孩子檔案列表", "/proto/me/children", "家庭成員徽章"),
            Triple("添加孩子", "/proto/me/child", "表單新增至 store"),
            Triple("孩子詳情 (Ethan)", "/proto/me/children/c1", "3 tabs 基本/活動/證書"),
            Triple("家庭天賦報告", "/proto/me/family-report", "空狀態 vs 優勢報告"),
            Triple("聯繫我們", "/proto/me/contact", "WhatsApp 示範"),
            Triple("關於 Aimeee", "/proto/me/about", "版本資訊"),
            Triple("補充家庭信息", "/proto/account/area", "完成度 60% → 100%"),
            Triple("合作與夥伴", "/proto/me/partner", "夥伴合作介紹")
        )),
        Triple("米星、AI 工具與會員", "Stars, Tools & VIP", listOf(
            Triple("米星錢包", "/proto/stars", "簽到 + 2×3 商品 + null 餘額預覽"),
            Triple("米星明細", "/proto/stars/records", "正負流水帳"),
            Triple("米星商城", "/proto/stars/shop", "全部商品 + 狀態篩選"),
            Triple("商品詳情 sp1", "/proto/stars/shop/sp1", "5 種庫存狀態預覽 + 兌換"),
            Triple("AI 工具（僅 2 卡）", "/proto/ai-tools", "獎勵 + 模擬小銀行"),
            Triple("獎勵（兒童任務星星）", "/proto/ai-tools/rewards", "家長確認打卡 + 禮物兌換"),
            Triple("模擬小銀行", "/proto/ai-tools/bank", "家長確認入帳 + 儲蓄目標"),
            Triple("選擇 AI 顧問", "/proto/chat/pick", "4 位顧問選擇"),
            Triple("AI 傾計", "/proto/chat", "私隱同意 + 配額模擬"),
            Triple("會員方案 VIP", "/proto/vip?tier=vip&billing=monthly", "3 級 × 月/年費 + 贈品帶條件"),
            Triple("會員方案 SSVIP 年費", "/proto/vip?tier=ssvip&billing=yearly", "hasBonusGiftStrip = true")
        )),
        Triple("姐姐日程與育兒", "Sis & Parenting", listOf(
            Triple("姐姐日程・日程", "/proto/calendar/helper?tab=schedule", "週切換保持已加入 + 全域 TabBar"),
            Triple("姐姐日程・放假", "/proto/calendar/helper?tab=leave", "對話 sheet + 2 管理 sheet"),
            Triple("姐姐日程・家務", "/proto/calendar/helper?tab=chores", "Figma 無畫面清單示範"),
            Triple("姐姐日程・小朋友紀錄", "/proto/calendar/helper?tab=child-records", "讀取共享 babyLogs"),
            Triple("育兒首頁（階段切換）", "/proto/parenting", "懷孕中 / BB 出世後"),
            Triple("孕期日誌首頁", "/proto/parenting/pregnancy", "孕中期資訊 + 8 捷徑"),
            Triple("孕吐記錄 CRUD", "/proto/parenting/vomit", "7 日柱狀圖 + 新增/編輯/刪除"),
            Triple("寶寶日常記錄", "/proto/parenting/baby-log", "4 TrackSheet 寫入 babyLogs"),
            Triple("成長時間線", "/proto/parenting/timeline", "記低第一次"),
            Triple("疫苗接種", "/proto/parenting/vaccines", "接種狀態切換"),
            Triple("胎動記錄", "/proto/parenting/kicks", "計數器"),
            Triple("待產包 / 待辦", "/proto/parenting/prep", "勾選清單")
        )),
        Triple("角色外殼與登入", "Role shells & Auth", listOf(
            Triple("姐姐模式（英文）", "/proto/helper", "Today's plan + range chips"),
            Triple("姐姐快速紀錄", "/proto/helper/log", "8 格快記 + 一鍵睇家長視角"),
            Triple("陪月模式", "/proto/nanny", "照顧須知 + 999 對話框"),
            Triple("長輩模式（大字體）", "/proto/grandparent", "字體放大 + 交接回覆"),
            Triple("司機模式", "/proto/driver", "接送行程狀態"),
            Triple("門市職員核銷", "/proto/staff", "輸入 4821 核銷 ord1"),
            Triple("登入頁", "/proto/sign-in", "勾選同意先可登入")
        ))
    )

    AimeeeScaffold(title = "目錄與流程地圖", onBack = { store.popRoute() }, showHubButton = false) { mod ->
        Column(mod.verticalScroll(rememberScrollState()).padding(16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
            SectionCard {
                Txt("角色切換（6 個角色）", RefType.s18, RefColors.ink, FontWeight.Bold)
                Txt("切換角色會重設導航到該角色首頁並套用預設語言（姐姐 = English）。", RefType.s12, RefColors.textSecondary)
                FakeData.roles.chunked(2).forEach { pair ->
                    Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        pair.forEach { r ->
                            val selected = store.roleId.value == r.id
                            Column(
                                modifier = Modifier.weight(1f).clip(RefShapes.r16)
                                    .background(if (selected) RefColors.chipSelectedBg else RefColors.peachSoft)
                                    .border(1.dp, if (selected) RefColors.chipSelectedBorder else RefColors.hairlineCool, RefShapes.r16)
                                    .clickable { store.setRole(r.id) }
                                    .padding(12.dp)
                            ) {
                                Txt(r.labelZh, RefType.s14, if (selected) RefColors.chipSelectedText else RefColors.ink, FontWeight.Bold)
                                Txt(r.labelEn, RefType.s12, RefColors.textSecondary)
                            }
                        }
                    }
                }
            }

            SectionCard {
                Txt("語言與會員層級", RefType.s18, RefColors.ink, FontWeight.Bold)
                SegmentedPills(
                    listOf("繁體中文", "English"),
                    if (lang == Lang.zhHK) 0 else 1,
                    { store.lang.value = if (it == 0) Lang.zhHK else Lang.en }
                )
                Txt("目前會員層級：${store.userTier.value.uppercase()}（切 SVIP 再開 AI 配額模擬可測升級彈窗）", RefType.s12, RefColors.textSecondary)
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf("free", "vip", "svip", "ssvip").forEach { t ->
                        PillChip(t.uppercase(), store.userTier.value == t, {
                            store.userTier.value = t
                            store.showToast("已設定會員層級 ${t.uppercase()}")
                        }, Modifier.weight(1f))
                    }
                }
            }

            SectionCard {
                AaPrimaryButton("重置示範資料", { store.resetAll() })
                Spacer(Modifier.height(8.dp))
                SecondaryButton("重設 AI 私隱同意（重播同意 sheet）", {
                    store.aiConsentGiven.value = false
                    store.showToast("已重設 AI 私隱同意狀態")
                }, Modifier.fillMaxWidth())
                Spacer(Modifier.height(8.dp))
                SecondaryButton("重新登入流程（去登入頁）", {
                    store.loggedIn.value = false
                    store.navigateRoot("/proto/sign-in")
                }, Modifier.fillMaxWidth())
            }

            groups.forEach { (title, enTitle, rows) ->
                SectionTitle("$title ($enTitle)")
                SectionCard(padding = 0.dp) {
                    rows.forEachIndexed { i, (label, route, desc) ->
                        if (i > 0) LineDivider(inset = 16.dp)
                        Column(
                            modifier = Modifier.fillMaxWidth().clickable { store.pushRoute(route) }.padding(horizontal = 16.dp, vertical = 12.dp),
                            verticalArrangement = Arrangement.spacedBy(2.dp)
                        ) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Txt(label, RefType.s14, RefColors.ink, FontWeight.Medium, Modifier.weight(1f))
                                Txt("›", RefType.s18, RefColors.textSecondary)
                            }
                            Txt(desc, RefType.s12, RefColors.textSecondary)
                            Txt(route, RefType.s11, RefColors.accentText)
                        }
                    }
                }
            }
            Spacer(Modifier.height(16.dp))
        }
    }
}
