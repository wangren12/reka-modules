# Reka 原生模块（.rkmod）

由 Surge `.sgmodule` / Loon `.lpx` `.plugin` / Quantumult X `.conf` `.snippet` / Egern `.yaml` 等模块按 [Reka 原生模块规范](https://getreka.com/zh/docs/config/modules) 转换而来，共 48 个模块。

- 格式：`schema-version: 1` / `kind: module`
- 转换内容：规则、URL/Header/Body 重写、Map Local、MITM hostname、脚本（legacy api，`script-sources` 指向原脚本地址）、参数（Loon/Surge 参数已转成 `arguments`）
- 原始作者与来源见下表 `来源` 列，版权归原作者所有

## 在 Reka 中安装

在 Reka 的模块页粘贴对应文件的 raw 地址即可，例如：

```
https://raw.githubusercontent.com/wangren12/reka-modules/main/01-didichuxing.rkmod
```

## 模块列表

| # | 名称 | 文件 | 来源 | 内容 |
|---|---|---|---|---|
| 01 | [Didichuxing.snippet](blob/main/01-didichuxing.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ZenmoFeiShi/Qx/main/Didichuxing.snippet/_end_/Didichuxing.sgmodule?type=qx-rewrite&ta | 规则 16、HTTP重写 8、Body重写 16、MITM 19 |
| 02 | [pdddk.sgmodule](blob/main/02-pdddk.rkmod) | https://raw.githubusercontent.com/Patato-H/rules/refs/heads/main/Surge/pdddk.sgmodule | 脚本 7、脚本源 2、MITM 3 |
| 03 | [bilibili.lpx](blob/main/03-bilibili.rkmod) | https://raw.githubusercontent.com/kokoryh/Sparkle/master/release/loon/plugin/bilibili.lpx | 规则 9、HTTP重写 2、Body重写 6、MapLocal 4、脚本 7、脚本源 4、MITM 6 |
| 04 | [surge.sgmodule](blob/main/04-surge.rkmod) | https://raw.githubusercontent.com/Yuheng0101/X/main/Scripts/GitRawAutoCDN/surge.sgmodule | 脚本 1、脚本源 1、MITM 1 |
| 05 | [umetrip.plugin](blob/main/05-umetrip.rkmod) | https://raw.githubusercontent.com/xingjiu29/Umetrip/refs/heads/main/umetrip.plugin | 规则 2、HTTP重写 2、脚本 1、脚本源 1、MITM 10 |
| 06 | [ChinaUnicom.yaml](blob/main/06-chinaunicom.rkmod) | https://raw.githubusercontent.com/moyuzaime/egern/main/ChinaUnicom/ChinaUnicom.yaml | 脚本 3、脚本源 1、MITM 3 |
| 07 | [美团去广告@ZenmoFeiShi 应用净化](blob/main/07-mt.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ZenmoFeiShi/Qx/refs/heads/main/MT.snippet/_end_/MT.sgmodule?type=qx-rewrite&n=%E7%BE% | 规则 46、HTTP重写 2、脚本 8、脚本源 1、MITM 7 |
| 08 | [中国联通去广告@ddgksf2013 应用净化](blob/main/08-chinaunicomads.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/refs/heads/master/AdBlock/ChinaUnicomAds.conf/_end_/ChinaUnicomAds | 规则 1、HTTP重写 3、Body重写 7、MITM 2 |
| 09 | [百度搜索去广告@limbopro 去广告](blob/main/09-adblock4limbo.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/limbopro/Adblock4limbo/main/Adblock4limbo.conf/_end_/Adblock4limbo.sgmodule?type=qx-r | HTTP重写 51、头重写 1、脚本 78、脚本源 1、MITM 463 |
| 10 | [知乎去广告@ddgksf2013 应用全面净化](blob/main/10-zhihu-ads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/scripts/zhihu.ads.js/_end_/zhihu.ads.sgmodule?type=qx-rewrite&n=%E7%9F%A5%E4%B9%8E%E5%8E%BB%E5%B | HTTP重写 26、Body重写 1、脚本 18、脚本源 1、MITM 13 |
| 11 | [小红书功能增强@ddgksf2013 屏蔽首页信息流Video](blob/main/11-xiaohongshublockvideo.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/rewrite/XiaoHongShuBlockVideo.conf/_end_/XiaoHongShuBlockVideo.sgmodule?type=qx-rewrite&n=%E5%B0 | Body重写 1、MITM 1 |
| 12 | [BiliTheme.yaml](blob/main/12-bilitheme.rkmod) | https://bili-theme.66617173.xyz/BiliTheme.yaml | 脚本 2、脚本源 2、MITM 3 |
| 13 | [高德地图去广告@ddgksf2013 应用净化](blob/main/13-amapads.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/master/AdBlock/AmapAds.conf/_end_/AmapAds.sgmodule?type=qx-rewrite | 规则 1、HTTP重写 8、脚本 10、脚本源 2、MITM 5 |
| 14 | [spotify.sgmodule](blob/main/14-spotify.rkmod) | https://raw.githubusercontent.com/SIJULY/egern-radar/main/spotify.sgmodule | 规则 2、HTTP重写 3、头重写 1、MapLocal 1、脚本 4、脚本源 4、MITM 3 |
| 15 | [Google重定向功能增强@DivineEngine 将.cn重定向至.com](blob/main/15-general.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/refs/heads/master/Html/General.conf/_end_/General.sgmodule?type=qx | HTTP重写 1、MITM 1 |
| 16 | [YuRedirect.sgmodule](blob/main/16-yuredirect.rkmod) | https://raw.githubusercontent.com/ios151/Rewrite/main/YuRedirect.sgmodule | HTTP重写 4、MITM 2 |
| 17 | [imdbapi_redirect_to_tiffara.plugin](blob/main/17-imdbapi-redirect-to-tiffara.rkmod) | https://raw.githubusercontent.com/DemoJameson/Proxy.Modules/main/imdbapi_redirect_to_tiffara/imdbapi_redirect_to_tiffara.plugin | HTTP重写 1、MITM 2 |
| 18 | [trakt_simplified_chinese.plugin](blob/main/18-trakt-simplified-chinese.rkmod) | https://raw.githubusercontent.com/DemoJameson/Proxy.Modules/main/trakt_simplified_chinese/trakt_simplified_chinese.plugin | 脚本 13、脚本源 1、MITM 7 |
| 19 | [Telegram.yaml](blob/main/19-telegram.rkmod) | https://raw.githubusercontent.com/IBL3ND/module/refs/heads/main/Telegram.yaml | 脚本 1、脚本源 1、MITM 2 |
| 20 | [XWebAds.module](blob/main/20-xwebads.rkmod) | https://cdn.jsdelivr.net/gh/fmz200/wool_scripts@refs/heads/main/Surge/module/XWebAds.module | 脚本 1、脚本源 1、MITM 1 |
| 21 | [AntiRevoke.plugin](blob/main/21-antirevoke.rkmod) | https://raw.githubusercontent.com/salem-2007/apple-cert-block/main/AntiRevoke.plugin | 规则 17、MITM 3 |
| 22 | [Google人机功能增强@NobyDa 解决Google搜索人机验证](blob/main/22-googlecaptcha.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/NobyDa/Script/master/QuantumultX/Snippet/GoogleCAPTCHA.snippet/_end_/GoogleCAPTCHA.sg | 脚本 1、脚本源 1、MITM 1 |
| 23 | [Egern.yaml](blob/main/23-egern.rkmod) | https://raw.githubusercontent.com/sub-store-org/Sub-Store/refs/heads/master/config/Egern.yaml | 脚本 3、脚本源 3、MITM 1 |
| 24 | [微信功能增强@zZPiglet 微信110解锁被屏蔽的URL](blob/main/24-unblockurlinwechat.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/master/Function/UnblockURLinWeChat.conf/_end_/UnblockURLinWeChat.s | 脚本 1、脚本源 1、MITM 2 |
| 25 | [XWebAds.module](blob/main/25-xwebads.rkmod) | https://raw.githubusercontent.com/fmz200/wool_scripts/refs/heads/main/Surge/module/XWebAds.module | 脚本 1、脚本源 1、MITM 1 |
| 26 | [闲鱼去广告@ddgksf2013 应用净化](blob/main/26-goofishads.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/refs/heads/master/AdBlock/GoofishAds.conf/_end_/GoofishAds.sgmodul | 规则 1、HTTP重写 2、Body重写 11、脚本 1、脚本源 1、MITM 2 |
| 27 | [skip-proxy-lists.sgmodule](blob/main/27-skip-proxy-lists.rkmod) | https://raw.githubusercontent.com/mieqq/mieqq/master/skip-proxy-lists.sgmodule | 规则 1 |
| 28 | [CADReader.sgmodule](blob/main/28-cadreader.rkmod) | https://raw.githubusercontent.com/Yu9191/Rewrite/refs/heads/main/CADReader.sgmodule | 脚本 1、脚本源 1、MITM 1 |
| 29 | [youtube.aioneas.hide-shorts.sgmodule](blob/main/29-youtube-aioneas-hide-shorts.rkmod) | https://raw.githubusercontent.com/Aioneas/Surge/main/Module/youtube.aioneas.hide-shorts.sgmodule | HTTP重写 1、MapLocal 4、脚本 1、脚本源 1、MITM 5 |
| 30 | [什么值得买去广告@ddgksf2013 应用净化](blob/main/30-smzdmads.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/master/AdBlock/SmzdmAds.conf/_end_/SmzdmAds.sgmodule?type=qx-rewri | HTTP重写 3、脚本 10、脚本源 1、MITM 8 |
| 31 | [美柚去广告@ddgksf2013 全面净化](blob/main/31-meiyouads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/rewrite/MeiYouAds.conf/_end_/MeiYouAds.sgmodule?type=qx-rewrite&n=%E7%BE%8E%E6%9F%9A%E5%8E%BB%E5 | 规则 6、HTTP重写 2、Body重写 3、MITM 5 |
| 32 | [BahamutAnimeAds.sgmodule](blob/main/32-bahamutanimeads.rkmod) | https://raw.githubusercontent.com/NobyDa/Script/master/Surge/Module/BahamutAnimeAds.sgmodule | 脚本 1、脚本源 1、MITM 1 |
| 33 | [AliYunDrive_remove_ads.lpx](blob/main/33-aliyundrive-remove-ads.rkmod) | https://kelee.one/Tool/Loon/Lpx/AliYunDrive_remove_ads.lpx | 规则 1、HTTP重写 2、脚本 2、脚本源 1、MITM 3 |
| 34 | [瓜子影视去广告@ddgksf2013 全面净化](blob/main/34-guazivideoads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/rewrite/GuaZiVideoAds.conf/_end_/GuaZiVideoAds.sgmodule?type=qx-rewrite&n=%E7%93%9C%E5%AD%90%E5% | Body重写 5、MITM 24 |
| 35 | [boxjs.rewrite.surge.sgmodule](blob/main/35-boxjs-rewrite-surge.rkmod) | https://raw.githubusercontent.com/chavyleung/scripts/master/box/rewrite/boxjs.rewrite.surge.sgmodule | 脚本 1、脚本源 1、MITM 4 |
| 36 | [京东历史比价功能增强@wf021325 慢慢买获取ck后使用](blob/main/36-jd-price.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/wf021325/qx/master/js/jd_price.js/_end_/jd_price.sgmodule?type=qx-rewrite&n=%E4%BA%AC | 脚本 2、脚本源 1、MITM 2 |
| 37 | [script-hub.surge.sgmodule](blob/main/37-script-hub-surge.rkmod) | https://raw.githubusercontent.com/Script-Hub-Org/Script-Hub/main/modules/script-hub.surge.sgmodule | 脚本 4、脚本源 4、MITM 2 |
| 38 | [MissAV网页去广告@ddgksf2013 净化网页](blob/main/38-missav-ads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/scripts/missav.ads.js/_end_/missav.ads.sgmodule?type=qx-rewrite&n=MissAV%E7%BD%91%E9%A1%B5%E5%8E | 脚本 1、脚本源 1、MITM 4 |
| 39 | [Pornhub网页去广告@ddgksf2013 净化网页](blob/main/39-pornhub-ads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/scripts/pornhub.ads.js/_end_/pornhub.ads.sgmodule?type=qx-rewrite&n=Pornhub%E7%BD%91%E9%A1%B5%E5 | HTTP重写 1、脚本 1、脚本源 1、MITM 2 |
| 40 | [微信小程序去广告@ddgksf2013 去广告解锁内容隐藏](blob/main/40-applet.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/refs/heads/master/AdBlock/Applet.conf/_end_/Applet.sgmodule?type=q | HTTP重写 2、Body重写 1、脚本 2、脚本源 2、MITM 35 |
| 41 | [12306去广告@ddgksf2013 应用净化](blob/main/41-12306.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Scripts/master/12306.js/_end_/12306.sgmodule?type=qx-rewrite&n=12306%E5%8E | 脚本 1、脚本源 1、MITM 1 |
| 42 | [酷安去广告@ddgksf2013 应用净化](blob/main/42-coolapk.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Scripts/master/coolapk.js/_end_/coolapk.sgmodule?type=qx-rewrite&n=%E9%85% | HTTP重写 1、脚本 6、脚本源 1、MITM 1 |
| 43 | [Keep去广告@ddgksf2013 应用净化](blob/main/43-keepads.rkmod) | http://script.hub/file/_start_/https://raw.githubusercontent.com/ddgksf2013/Rewrite/master/AdBlock/KeepAds.conf/_end_/KeepAds.sgmodule?type=qx-rewrite | HTTP重写 14、脚本 3、脚本源 1、MITM 4 |
| 44 | [小红书去广告@ddgksf2013 去广告去水印](blob/main/44-xiaohongshuads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/rewrite/XiaoHongShuAds.conf/_end_/XiaoHongShuAds.sgmodule?type=qx-rewrite&n=%E5%B0%8F%E7%BA%A2%E | HTTP重写 9、脚本 17、脚本源 1、MITM 1 |
| 45 | [百度地图去广告@ddgksf2013 应用净化](blob/main/45-bdmap-ads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/scripts/bdmap.ads.js/_end_/bdmap.ads.sgmodule?type=qx-rewrite&n=%E7%99%BE%E5%BA%A6%E5%9C%B0%E5%9 | HTTP重写 6、Body重写 4、MITM 4 |
| 46 | [百度网盘去广告@ddgksf2013 应用净化](blob/main/46-bdpan-ads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/scripts/bdpan.ads.js/_end_/bdpan.ads.sgmodule?type=qx-rewrite&n=%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9 | HTTP重写 11、Body重写 1、脚本 3、脚本源 1、MITM 2 |
| 47 | [墨鱼去开屏2.0去广告@ddgksf2013 已抓包400余应用去开屏](blob/main/47-startupads.rkmod) | http://script.hub/file/_start_/https://ddgksf2013.top/rewrite/StartUpAds.conf/_end_/StartUpAds.sgmodule?type=qx-rewrite&n=%E5%A2%A8%E9%B1%BC%E5%8E%BB% | 规则 6、HTTP重写 452、Body重写 18、脚本 32、脚本源 29、MITM 437 |
| 48 | [ScriptHub.Egern.sgmodule](blob/main/48-scripthub-egern.rkmod) | https://ddgksf2013.top/module/ScriptHub.Egern.sgmodule | 规则 1、脚本 2、脚本源 2、MITM 3 |
