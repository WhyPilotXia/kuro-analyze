# 库街区签到流程抓包（脱敏版）

> 来源：captures/kuro.flows（mitmproxy，App v4.0.0，MuMu Android 15）。
> 已脱敏：JWT token -> `<REDACTED_TOKEN>`，手机号 -> `<REDACTED_PHONE>`，UID/用户名/设备型号 -> 中间`**`。

======================================================================
## POST https://api.kurobbs.com/user/sdkLogin
_来源: native  UA: okhttp/3.11.0_

**请求头**（省略 cookie）:
```
osVersion: 35
devCode: 79075B2FABC11514D9388E3D2C1928B791D628CA
distinct_id: 98357b3c-54df-4444-abde-eec1d0b99a44
countryCode: US
ip: 10.0.2.15
model: V**A
source: android
lang: zh-Hant
version: 4.0.0
versionCode: 40000
channelId: 6
Content-Type: application/x-www-form-urlencoded
Content-Length: 89
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
User-Agent: okhttp/3.11.0
```
**请求体**:
```
code=652346&devCode=79075B2FABC11514D9388E3D2C1928B791D628CA&gameList=&mobile=<REDACTED_PHONE>
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "enableChildMode": false,
    "gender": 3,
    "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
    "isAdmin": false,
    "isRegister": 0,
    "signature": "梓喻不知道捏",
    "token": "<REDACTED_TOKEN>",
    "userId": "25**43",
    "userName": "星**1"
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "1069351d-6a1e-43ef-8f28-48df37c85b8a"
}
```

======================================================================
## POST https://api.kurobbs.com/user/signIn/info
_来源: native  UA: okhttp/3.11.0_

**请求头**（省略 cookie）:
```
devCode: 79075B2FABC11514D9388E3D2C1928B791D628CA
ip: 10.0.2.15
source: android
version: 4.0.0
versionCode: 40000
token: <REDACTED_TOKEN>
osVersion: 35
distinct_id: 98357b3c-54df-4444-abde-eec1d0b99a44
countryCode: US
model: V**A
lang: zh-Hant
channelId: 6
Content-Type: application/x-www-form-urlencoded
Content-Length: 8
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
User-Agent: okhttp/3.11.0
```
**请求体**:
```
gameId=2
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "continueDays": 1,
    "hasSignIn": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "2f3cc4dc-373c-4412-b5cd-d49b69040c50"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/surface
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/surface
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 8
Accept: application/json, text/plain, */*
devCode: null, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "defaultStyle": false,
    "fontStyle": "{\"main_bgColor\": \"#B8D9E5\", \"cycle_dayColor\": \"#666666\", \"rule_textColor\": \"#363D58\", \"extra_textColor\": \"#1D1D1D\", \"main_titleColor\": \"#FFFFFF\", \"month_textColor\": \"#1D1D1D\", \"cycle_titleColor\": \"#1B5FB8\", \"extra_dayBgColor\": \"#F9F9F9\", \"switch_iconColor\": \"#FFFFFF\", \"main_titleBgColor\": \"#133155\", \"extra_dayTextColor\": \"#666666\", \"cover_roleNameColor\": \"#FFFFFF\", \"cycle_timeTextColor\": \"#666666\", \"month_priceNumColor\": \"#494848\", \"patch_baseTextColor\": \"#373A5E\", \"common_moreTextColor\": \"#458EEE\", \"cover_signNoticeText\": \"#FFFFFF\", \"extra_priceTextColor\": \"#306EBF\", \"month_todayTextColor\": \"#FFFFFF\", \"switch_turnOnBgColor\": \"#004CD8\", \"month_noticeTextColor\": \"#A1A3A9\", \"priceRecord_timeColor\": \"#AAAAAA\", \"switch_turnOffBgColor\": \"#7B7B7B\", \"common_popupTitleColor\": \"#FFFFFF\", \"common_priceNumBgColor\": \"#000000\", \"patch_coinNumTextColor\": \"#363B58\", \"month_noConfigTextColor\": \"#696A70\", \"month_otherDayTextColor\": \"#AAAAAA\", \"priceRecord_borderColor\": \"#B3B8CD\", \"priceRecord_itemBgColor\": \"#F4F4F4\", \"common_popupBtnTextColor\": \"#FFFFFF\", \"common_priceNumTextColor\": \"#FFFFFF\", \"priceRecord_titleBgColor\": \"#E2E4ED\", \"common_emphasizeTextColor\": \"#306EBF\", \"priceRecord_baseTextColor\": \"#363858\", \"signSuccess_priceNumColor\": \"#373A5E\", \"signSuccess_noticeTextColor\": \"#646679\", \"commonPostTitleAndUserNameColor\": \"#1D1D1D\", \"commonPostContentAndUserSignatureColor\": \"#666666\"}",
    "id": "45",
    "imgInfo": "{\"back\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/50a95c42330f4268a2e52fc0c0b4c83a20261109.png\", \"logo\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/2f7c81a90300469d93d07dd635eda62b20261109.png\", \"webBg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/1065fa0e391041fca3bee973c36efd0e20261109.png\", \"cycle_bg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/426d19bc96724ae3b8d5859684e8b92720261109.png\", \"extra_bg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/1dffd2e6f0fc437190fc26eebab4111320261109.png\", \"mainInfo\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/96d84b0efa8844f49fccc4c444df860b20261109.png\", \"popup_line\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/af856f5ea7904ce29191d23569ec878620261109.png\", \"popup_boxBg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/678b36c09c3b4b85b0303560da7fd17b20261109.png\", \"main_coverBg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351591/0fc4f0c8bd6145eea896b2236f229a0e20261109.png\", \"cycle_titleBg\": \"https://prod-alicdn-community.kurobbs.com/signSurface/rbzlutc1794209351
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/initSignInV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/initSignInV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "disposableGoodsList": [],
    "eventEndTimes": "2026-12-31 23:59:59",
    "eventStartTimes": "2026-12-01 00:00:00",
    "expendGold": 200,
    "expendNum": 3,
    "isSigIn": false,
    "nowServerTimes": "2026-12-16 11:07:46",
    "omissionNnm": 11,
    "openNotifica": false,
    "redirectContent": "taskCenter",
    "redirectText": "任务中心",
    "redirectType": 2,
    "repleNum": 3,
    "sigInNum": 4,
    "signInGoodsConfigs": [
      {
        "goodsId": 43010002,
        "goodsName": "中级共鸣促剂",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png",
        "id": 2666,
        "isGain": false,
        "serialNum": 0,
        "signId": 80
      },
      {
        "goodsId": 43020002,
        "goodsName": "中级能源核心",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78c4b4496ae24e43a6bc014985a9f11420260922.png",
        "id": 2667,
        "isGain": false,
        "serialNum": 1,
        "signId": 80
      },
      {
        "goodsId": 3,
        "goodsName": "星声",
        "goodsNum": 20,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/288a1dbbeac04e4fa64435216c71880720260922.png",
        "id": 2668,
        "isGain": false,
        "serialNum": 2,
        "signId": 80
      },
      {
        "goodsId": 2,
        "goodsName": "贝币",
        "goodsNum": 8000,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78cc79029e6d44be984eef2645b1561320260922.png",
        "id": 2669,
        "isGain": false,
        "serialNum": 3,
        "signId": 80
      },
      {
        "goodsId": 36000002,
        "goodsName": "中级密音筒",
        "goodsNum": 1,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/22b5394c3f5a43f49869e6388e83339720260922.png",
        "id": 2670,
        "isGain": false,
        "serialNum": 4,
        "signId": 80
      },
      {
        "goodsId": 43010002,
        "goodsName": "中级共鸣促剂",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png",
        "id": 2671,
        "isGain": false,
        "serialNum": 5,
        "signId": 80
      },
      {
        "goodsId": 3,
        "goodsName": "星声",
        "goodsNum": 20,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/288a1dbbeac04e4fa64435216c71880720260922.png",
        "id": 2672,
        "isGain": false,
        "serialNum": 6,
        "signId": 80
      },
      {
        "goodsId": 43020002,
        "goodsName": "中级能源核心",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78c4b4496ae24e43a6bc014985a9f11420260922.png",
        "id": 2673,
        "isGain": false,
        "serialNum": 7,
        "signId": 80
      },
      {
        "goodsId": 2,
        "goodsName": "贝币",
        "goodsNum": 
```

======================================================================
## GET https://prod-alicdn-community.kurobbs.com/signInIcon/288a1dbbeac04e4fa64435216c71880720260922.png
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应 200**:
```json
PNG

   IHDR         \r¨f   tEXtSoftware Adobe ImageReadyqÉe<  iTXtXML:com.adobe.xmp     <?xpacket begin="ï»¿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c145 79.163499, 2018/08/13-16:40:22        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:da2eeeef-6ee4-1145-b4e4-3d5403c15028" xmpMM:DocumentID="xmp.did:DF48CB7499CC11EEA2A09863B7D4A001" xmpMM:InstanceID="xmp.iid:DF48CB7399CC11EEA2A09863B7D4A001" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:0b5411b2-70f8-f746-9cd2-ff244174a303" stRef:documentID="adobe:docid:photoshop:124de4f1-3d66-11ed-9195-a78a8dec2678"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>ÝAä  IDATxÚì]`å±þ¶Ü^¿Sïe¹Û²Ü6.4éÅtB$TB
P@ @B(PSm:ÜpmÉV/×ûîíù÷d;å%¤¼wà·t§Ý½Ý½o¾f~É4MØb-¦Èö-°Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Å l±Åÿ]ÔËhÕsaæóP<.Z®f6Iu!#2Ø;,ÏÛátÃå/Äú÷M/¢QJcïÐè¶7\á¯[Ùáidè¥zf 0ô3Þô±VÓ4m °åß\&uæN}jÊgmxk3UUh=þ<Æ}l±]'ûºwôÔ_ûÂ/_*»}ùýÙCO;/HðULD°nzý}}l±àã)5ógN9ïÁ?<²FÄz¡|Þ	ZqC%Â½pë¨2¶ûã0åÀö7h-ÿøKJ1²ÂHo'v·¢¢¾	»Ù>¹<åcá-s,m{ë0DÂìoÒØò/£­»NÉ@Ðé@*D¨ÇùKÅ+O?D,	ª\rðóÙÄÀ:Úç×ûÀ]ÚÅY¼þN_$9`æ³ö7iÀ0¢ª4,­T,HÃãTPáW±3íÅæé8è¥xî×Àô"OV¶tìôlxüÞ|.Í °vH¾¨îjäõÄGrù}®iØ,À [þÉeu2éNWÃæî8Ê<~¤b	rÜ	Xµ|ü./Üe£QÚtú¶<»ö« fP3ó:lXLÃ}tb+¿°å_l$ËÏã$e6 *
Òá´´´`ÑÃèêLadCÔµÀ_5ÙOû=+ÔNvA;ÚwÒ þ%HO¥	 \p.yøh¨3?q:¼5åÇâ0õ4Ñüê¦§¯l1íûI@Ö
6â	BVpÐ C­%=2Y×á f6Hd  «
Jø=*â½5gN9õ8Dwí¡kPaå×Mã»ªC½ÆHGæä3!Aÿózò#ÔSÝVIºß¶giÇ lùÇØdfãÝa[SQáÐÈ¯ÏÐ	«ºb&<ñ<x÷ï§à/ñ#³~2Æ-¼_¸sy´ý2·)qÃCÜ¥ÓÈ¬hö·kÀ0	Ãu& 'á#L	QHeÉ­_¿¹3¦5ãÄsNÁïïü=<SÝP4ý»ÞGÃØhl^ØµaÕãD»uMDÞHá£ÈåÅ´ æoB&²ÅÖ, lùÒÝ_9 H¿*  ÈÈD{cO=Þ÷rÙ$@ÓTôìÙ³ÏAhÏûÇDÂ«Iéna>|oÓÌ#Ùß¬ Ã 8À0Þ¾UðçÉdCu¸dVcå~;Ú1¶e8ñH<ÿUhÜB>Ðãè¥1å¨+°ú¡ïÜÞù»åäuÃ"=&ü_#ö,ÀG+±þÅ á$ÒFÅ\ªb èÎ GàØÓOD?oÊf*1¾þL9äÞýyy_zîG8Ä´¤ 6 #±fe ¯½Ç¢Ë|éD¥A/ÓD~@÷1:.[=í]P]nÚZÓ¡ më6ÔL;#Æ¯¥7°g[l øïÌ`§Õ¨$èÖHdàõºDaÂ£p+ÀÂÃÑÖI(./ÍI ¦@É'±«=Ný6ügÐ^±o©-6 ü÷È`¼Ðn£iø=ßí¾¾B_s:°gK6ó¶ <#àôùw£;^§|cwÒ¡ÆÚ·Õ þÂ®.@$b@iQ²Yk>ßïv@ç.1ä31T8å¬cyÞP´9dþ£Ï­¡Ô.ÆAq!¬°Ý þé,@4<ØtSQUÄ\PU\BÃãÑ°cã :³æOD_oXd6rDîMçulØ¸cý,êêé¸OÚ¶-6 ûºÑ%P	8S:úÂäÏûàPTaäx¥"T{pØÓ1ÐÝÅáD"êNäÆÈ±±-g}C>}}{m±`Hg6`Orp»S)  ¸uzc0 |U±tNK51Îà¤e0bD	B¡`y@@¡í]*:v·"åÃÎü<û4&Û¸-6 !Àð«]%"¡p(/TRâX4ÿîP_,Ü ~Ýß1É~7>nºvwB*¸y=G
```

======================================================================
## GET https://prod-alicdn-community.kurobbs.com/signInIcon/78cc79029e6d44be984eef2645b1561320260922.png
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应 200**:
```json
PNG

   IHDR         \r¨f   tEXtSoftware Adobe ImageReadyqÉe<  iTXtXML:com.adobe.xmp     <?xpacket begin="ï»¿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c145 79.163499, 2018/08/13-16:40:22        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:da2eeeef-6ee4-1145-b4e4-3d5403c15028" xmpMM:DocumentID="xmp.did:D7A2038599CC11EEAE9BF513C3D10E4A" xmpMM:InstanceID="xmp.iid:D7A2038499CC11EEAE9BF513C3D10E4A" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:0b5411b2-70f8-f746-9cd2-ff244174a303" stRef:documentID="adobe:docid:photoshop:124de4f1-3d66-11ed-9195-a78a8dec2678"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>½.é  ÄXIDATxÚì}`åµõÙ®]iW]²dÉrorï°i6=$¼T	éí%¼TÒH!½NB1¦l0ÆÆÆÆ½Ë¬ÞWuwþ{ï73;»!á'yÌ|HÞ2Ú{n;÷^Í0¸Ë]îúÏ\º{
Üå. Üå.w¹ à.w¹Ë w¹Ë]. ¸Ë]îrÀ]îr îr»\ p»Üå»Üå. Üå.w¹ à.w¹Ë w¹Ë]. ¸Ë]îrÀ]îr îr»\ p»Üå»Üå. Üå.w¹ à.w¹Ë w¹Ë]. ¸Ë]îrÀ]îr îr»\ p»Üå»Üå. Üå.w¹ à.w¹Ë w¹Ë]. ¸Ë]îrÀ]îr îr»\ p»Üå»Üå. Üå.w¹ à.w¹Ë w¹Ë]. ¸Ë]. ¸Ë]îrÀ]îr îr»\ p»Üå»Üå®ëå}=8MÓÜ+ôÚ¯
Ú´KiiçÓö½Â{s÷Óî ÝC»ví÷þ}Ë0 ÜõO_~Ú£iO£=öSØhÏ½VÈ¤}v3íÚµæ¿wÑÞmÃ {I^ÇJöõJ®ðøDSÐÒO{,íb~2ÊB,¯ ±X>rb¹Èæ¡´¬E%ÈÊÀç +¯ÇÃVô#\óçÐÐzã=èïC<ÞæÆzÔ×@wW:ÚZÐÞÖ¶ÖfôõöXo­§}ö´7Ñ~ö×pÀW¿*iO{	í³hñaäâÒÑ4u&FAiy%Ê+Æ"çXØ }# L ABýJ÷ _îFÛëõÂãá>h!:Öà@?â=ÝèìhÇÉGP{â(N?½»_@CýIyÎ\Gi?Jû)ÚLpÀ  N³Ø__D{-íe¦iÊ±P6º
S¦Ï¡å!7w¼©¿²K}hpn¾$	|òenNº7ÒU?ÿÐuº\ÍþêNV~O@'ÌBþf[KZi7µ°{çVìÙõ=Úc|Ú;iÿÅÍ. ¸ àúi¯¦½­y6ågÎY±¦`úÌù0y:"øIàzH»vttÐ÷6Îtñù'´é§!ÏÒÿH =]z½d%Ô ¿Ïz/ß*"ÉDÒF	]W¯gpðèü®!õßD(+@!P8¾>t¶·bïØ¹ý9¼´k;¶>»Q@ÖÚ÷Ñþ+í'\ pà?Iè9%{%íËiC;Âfügcjõ\Ñò£ÇS¼§»$DCC*¾6HÐï	mq%° ³ßO¾~Y!6ÿ}ð	2o6ýÙ§çßûûè=FÇTÂoB«xÝ4ýCt,Ï»´<ìNÐß¤÷±ÕÑ××OÇNøX4MW `»¡`@,Hv½¾ûö¼({ÓðÄ£;AëyÚëiöq \ øw]3h_EûÚùÅX²ò\TÏ¹W ¸¤²_ýh¾^|^,ml $ì>äd ^òÍ=®n´¶¶_ÞÞÄ»{ÐÕÙ%»£½]ôï~Øx\~2 (ðP÷­÷>/A2íÃ!Òäad6æÆËÍAiõ iøläççÒÎC0Aqp0îî^²Pzé÷A:²`WÀ ¿ ¾Çöì~	zâlßºÉLþö/i?â ÿ.ëÚoãk×ùKÎÂÕk1Ìüª	$}hi>¾Þ^Ñ´|XËÐüDcÙæÅlèë7Ô7àØÑhijD;	~}]ùÞÍ¤eÉ-`-NÚ;bAöAô#//Yôo[éÛw¬úP{[îXôÒgbpÇ{àøB2!nD^^.Fh¡ ¨ee¥(¯(C.EV8"AÄöÎ´Òqd½ø<ºír°_ÂâBù{Û ßð ¸ÿ7ô}ZøÃ<Kû^Ó*èwÀ7Ú")Ã[hßJ{RyEÎ8{ìªqà$µÖÝÕ)Ú/kQ¾B¬ÝGö¡½¥ÍMMhnhÂþ}qôð1ÔÕÖ¡¹¹º×X~ò
òQRZ¢¢ÂÑpf³D[Èø~Mþ.P*4<H*ýô$¹ñÞ>´wt¡À 'á¬9~>S3ÑÖÒÆ&1åò1zô(TêêÉ(]ìÜ\²bèè&£ï$ÍïXÇAôÙ(UF.LÇÄ_ÿò<±áOØúcd¾FûP$ \ x]/fÚýísoü¤iXwùXyödú££­4^³mÒ÷õðäbtYBúIØjkj°}ÛØöÜØ½ôº¬ìlÒ¸%8u2FáÔ_9
éßÙ¤Ñs¢9ðKÀA;¨]yìKéÍyG.æ;©4v
```

======================================================================
## GET https://prod-alicdn-community.kurobbs.com/signInIcon/78c4b4496ae24e43a6bc014985a9f11420260922.png
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应 200**:
```json
PNG

   IHDR         \r¨f   tEXtSoftware Adobe ImageReadyqÉe<  iTXtXML:com.adobe.xmp     <?xpacket begin="ï»¿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c145 79.163499, 2018/08/13-16:40:22        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:da2eeeef-6ee4-1145-b4e4-3d5403c15028" xmpMM:DocumentID="xmp.did:1A133159882611EEB148D6F17F649206" xmpMM:InstanceID="xmp.iid:1A133158882611EEB148D6F17F649206" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:7c355895-1171-d545-8503-8646d04c8aa3" stRef:documentID="adobe:docid:photoshop:124de4f1-3d66-11ed-9195-a78a8dec2678"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>ÏlÃ  ¼IDATxÚì½¸%U.üVÞ9cgèDÓÐä¤DPÔ1auÒU®Î¨¿iÔu® I24 M#ÐtÓ9çsúôÉçì}v®]iWÕýVÃü>÷çþ­gqv³wÕªÚõ½ßû®õ­oq®ëÂ7ß|ûÃ4Þ¿¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ùæo¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ù ào¾ýM|£_ Çq¿ãfËfÿÅSRsÿoU3ÿïû/Cyã8EõzÝêÿëº> ¼pæ7ùõÔªÔ.§ÖG­Híyjcäp®Ë|óÀ_gþ·Fç×ß{%µOP»ÚôRrPQSÀª¦±?ÛÔn¢ö=ÿ1óí¿­3ü®)ÈïXGyëYÔ¢,zSÛNm¸¡±ÙÙYö¥Ô>CíÃìLKÖ!ÙÜ®ÁU¨©9T,	çèfn:j ¹áxaÓ&Ôj5v'¨½mHþËo¸/|	àÀ¼5Qûµ¨µ±_$2°9ÕÒ\³ú/~(Ý¹Ë/FÇÒó]×P9½V¤÷0Ì<\Û¡àG2A8 !¡³«ÁÍNNp÷üâçfúõþ+À  þÐàmT¼+ÞÜ3Þ.  Ø°Â­Uæ¸öd¬ìB_W}Øu[ÃËÆ±ãtj²ADÁ*Cæïï&ý[SU´gBXÔÇvÐÔÆ]û09~¼(ÀÐ8¦´kªeîMÏbfÆ½ÔÖþ#p} ðÀÿ| è¦ö,µÁ%ç Þ·b¼Õµ*U.ÑÞD<(Ã ¿d	íDýOÏqï¦}Èª6­ìF!$DQ7uúÉãÊó{ÑØ-ð³º5»Ñ1DÂ
B0lóÎµ]^»HÄc°k%<¼ù\õïÏ¨ýè·> ø ðÿ ¾ÿsj7'ZûÑ´ôlpìEä`@Ä@[´Q2QaAlÙwûOCE"tJ$AQ_C$ÑWbýò(ýÕìØù
Ú£úhL´Á5,ØVÍ'_®[tÍ¾eXôRØÄLn:çêùnbø8ëç­Ô>ùAC×;¡ ¾ýÉï+ ¤Ö×uÖåP¢Iº
­EKÛ:¤Ò½PM WÈñeJñD ÇoB®TA"¾Èî_ .8¤óûWã.Ã«/þ
Cç	ä±¨)ÄrFUZ.Á4	,Â°t@ãéÃtp»À4¥©?tèñIì?pÇwï`ý½ÚR«ÿ 8> øæÀ¿ÍBÔFp¬¡ÿüwÀ´4rþxWFcçzXNa¨9,Ewòn1¢¨­"7ºr04>Où"àEþTßzSí8}ôv´tBg¸¢ÁS¤§ÈNq[à%8u í
°Ðõwv,ÇäèØA1T2¶6Ì¸ù[ßd_ |7µM¿Áð!| ðà P;ÜØ·
ík/V.À ½-ÊaâÍ°H»7R@v!ËQò*Ì¤åm!CÍDP ]gZ9ïwDÛùÔ"±*BúhJeWH÷ST$zG#ORg_ O CÎÆ)ôy	ºIÿ®»$pÉù×ò¾(×¶A¸@`#! §»ûvíÐ9äbÎÿAj-° öqÿ ðÀßw h¥6Ñ»þJ´óVT§'È©óDñ%HH, LNK.O\BàE	.GÁ!}O^±çÈQ8b
l°Ï D÷¡«±tC'äÞW×uxÁ´)ú ÅïXì>ôEÐ¿¸4}#"tÝòÿêYw|Æ,\ù¶@¯	$Õb	ÀE^ðÊC÷?pÎ®];Ø)¾Níocðß> ø ðû +©íYrÅ{ÐzöÕ¨UÊÐ«Eð,O+ÀÔt0bÎô<^3Jíp[zlë^dFµLo3TXUìºÛO¡¥Ul$ç©ñpæàtLÛèÞ¿©ðLéËô{ú¿! t$	Çsv«nC¨Ã$T±mÆ
lì³A%W6ý
Ý½
```

======================================================================
## GET https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应 200**:
```json
PNG

   IHDR         \r¨f   tEXtSoftware Adobe ImageReadyqÉe<  iTXtXML:com.adobe.xmp     <?xpacket begin="ï»¿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c145 79.163499, 2018/08/13-16:40:22        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:da2eeeef-6ee4-1145-b4e4-3d5403c15028" xmpMM:DocumentID="xmp.did:532830AB881E11EE87FDC6309EA04E5F" xmpMM:InstanceID="xmp.iid:532830AA881E11EE87FDC6309EA04E5F" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:bc64ddcc-8160-0341-b6c4-d58706601f39" stRef:documentID="adobe:docid:photoshop:124de4f1-3d66-11ed-9195-a78a8dec2678"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>~K° ¬gIDATxÚì½	¸e×U¸öÞg¸ÓUi(É%K¶lËx0ºÛ4£$¸Áá3Sã@ÀáKB&|&tÓÁÁ6gK²-ÉXóT*Õ\õêw<÷{÷ú×>÷UôÞ»÷É&´ýTïNç{î^kýk­ý[ý@ò1zîçïGÅe_ÚOÉÜÈ7FÙßëó,ÿêKîuåmþWU2¢BË4)ÃÏ¯fÎõRÿyì[«ª§dÏ6è+êä¬<T-Ud?/!{rÜÞK~B¡ê)»Ruÿá
Rz6!×IïnRqb_Ãi§ô¾¦sì9~ZN.ás	ùrÐ¿Ï[ÏvñzçRCÔçÛ×»Ðpø¬®pÝv\õ?rØ©*??çsIÜØ/ýÙtðìöC\·@zß¿¯rÍÝvË&ÏÜ¿éûéçLíóÇõC2{WÒÀOãWbbEù¯óëUïl+U)Õ¥jRõL9ãÚÑæç*¥ö°u"¥ªüX%ggÊýöìæDS.aãÏù U*bïCoEDÝPá7æûål¢ÆÎB9_°OZ­°¡ý*9¶ñâ)¾òqØ¹^à?¿:½MÁÀùÊ^¨áñY#>.¿¯Kð>| ­©ÿß»àêUp$TÍø^UæÏ1Fé§®¤âØ4©(å:Õmó{v´0qÉOð©}ÿT92)Kjk?ýwkø¥ Èmø|Ø%tÏv$ºÂ)7bj®En©®t½ÏVfÈ±"Âë1ödÝôt#!q
k±c$Àe{ã¨«øÿ®8ºllè­°csØ¬sM³±Åy°e+v¹B4gGáÔX¦(	Ö?GtÇ(J©iF+5v$|ÂìdBDTøP)sáÏbO3º`ÆÁ©ñT¹&§ñfÄ@z*#rìØWOM®?îúþÞoßÂhOo¦pÅSpdð| ü^~7úûéÑûÒ(¾QDw[8MÑÄsàøGO·°øÿn°4l]¨d¡zHCUT3dÖbàÏÕx¡¼ql¤2Y6ª£åé1îãìcíØ¨íRM`´]afÀÇQ0.I`¸|h5Ç"Æl¨©Qp*Î§ ü·Öp*ÄÁØáÜçÏ¥ô¨ßàÇ£NAãsñk¼>Ó0}¹@ýK5ËUT2MáÏEpn$B#éD÷/"³EF/?®¡á¡½üºÂÁ	:ÑùÃó*ýøÕ®x`§Kÿü:B2\úÍ¸mÀý§ÿ­¥Ï!oæ4 ©ryÒÛ÷±=kw­ÖÑ  b=s T6ð«#³éRqjÜé]æó?îüãDþíDQDFÎÙ¨&ùIÈí9ÜbÅé¹®çÀìª ©äçöcZµ"ålîtc|Ççëfóçä}6¤5~º¢´8À(QBâ|Ê¯rIìãÎ4v\áÏ³Í
M°!/U`ëìpTçs£éV~>£9W<b¥"×EÞÁ\LuP#P@rRöoÄ>ýô!"~?§ÇÀÔ® îjF¨HPñÀÝÿoWY|zß
/<G*eDrµ	JPOþÃ^·¡3PÏ¿É Cìâø$¥q¢çÖQýE8Ée!õÞ®5Zã(Öa^pJ#5rtË¹2çæ¼°ævbÏU§w¯ù¿W+ÆJ ¯¶ÞÀÀx+ív±Æ°Øyh¼ß¯ýÔ)Dp6fÍ÷!ªö2P.	x"¶ßsfÎÆ£K¨ú¿mæÄð!4?Ï¦Ö)r;),rºdÚÙT!ÎCV{½vµ×Õs) 
ºránÍ;2Iµ ó%ç¨%¸Ë»ÄòßæÈ¢*"¤ÞÙQö\]þF}b>6Ò
vD=1æôÎj\/{jÌUÿÉ½ð^¾ð´ "üv#ÍÞóýÏYÙ7u7  ³o4/¦ì®]¨ $ÍùÓ¾n^|zGGjl9³U+³ªëG§rx]h¸,ÆÃpZ£0ÇPÂh¶Þské¨ÖW¥@\^	|çÇíjÕ	Üï)5"è®W5uÿtÂ!âwg£VìlÏ®1ÆçÎ"ï`Îð}8¾K 8'8ø|lÍ9¾c´¡«|¥TïðZ6Â*+a'òQCN¿w´\,YVYº¢2{AeÙ¢
Õ¼£vD#é
zB/bÓ×Èÿ¤Å¹ÁÍu¼SvÆÈãc}%1÷_#F%|¼ÉÅDGiHáKN(=¨ì+{ù÷UñðN2V}Q3ÎIR~jÛÚÉsàÊGÂî¯¿Æ6ræÊ%TÎ)¿Ãõ,JspEZÈçÝZ±1/ÈóUNÁç[b+H\þÐ¢K»íBÔtWI±>Í
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/commendPost
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## GET https://prod-alicdn-community.kurobbs.com/signInIcon/22b5394c3f5a43f49869e6388e83339720260922.png
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应 200**:
```json
PNG

   IHDR         \r¨f   tEXtSoftware Adobe ImageReadyqÉe<  iTXtXML:com.adobe.xmp     <?xpacket begin="ï»¿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c145 79.163499, 2018/08/13-16:40:22        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:da2eeeef-6ee4-1145-b4e4-3d5403c15028" xmpMM:DocumentID="xmp.did:7A998959881E11EE96478EA42575430C" xmpMM:InstanceID="xmp.iid:7A998958881E11EE96478EA42575430C" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:bc64ddcc-8160-0341-b6c4-d58706601f39" stRef:documentID="adobe:docid:photoshop:124de4f1-3d66-11ed-9195-a78a8dec2678"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>ðòð 0[IDATxÚì½	e×Q&ç{ï[s¯Ì¬*-U¥]¶äMòl66Õðuièe>f^>àkº=4k7Ð0ÁMíö&[Â%cksI*íª½rÏ|ëÝÎÄqÞ¥T¶µy¥¬Ì÷Þ}w9÷DÄÄ1Þ{ÚÙv¶íæfw`gÛÙvÀÎ¶³íl;
`gÛÙv¶°³íl;ÛØÙv¶íÜÞ¢¯ö ïþ¿2Ã¿LxéÃÏ²|ê:%ðÕTùõ2ôÙGø¯üÙ¸ÕÑóÝTè¢¯¥Õ(¥ì9?ãDÓ-wÒÃ¿@Ô¼¨u/Ï;¿@ÔéUR6'<ê3DÖ&Ù¶tø½d¨Æ¤¿Å¿Ýgûóï²Ã¯c¢Çx?â÷fx¿6?«ÝS¼/§×%Ê66ø<
ïááý·>~¨Ë×aøuÊß»áJ¢õ6Ñ=ÇøØ¢Yþü¡%¢Û'ú_¾h±Oô¥_ÓÅD|-=Êóq_3Gt|èùXÝó.ÅdZás/ÕyÿÃ!ºî]üú8Ñ
»ÆÇ-ùºh_óuÍmÝ¼@{nßCÉÜßÓã¿{Ñoç±8Dtrè³ûVù3¾þ+>Ltýïð½î"ºð$Ýôã?LåÕôÁßúK¢5©÷ý÷»®'Úõ
¢}_×ò¿ý_8ÀÂoÔùÇ"ð¤Ãò¼nÿk(OÑRq©ñJÃ§nGÕïl;Ûs ¼'ã,á?STQCEð¼m/ Âÿ,¥åâ^~£©oêÁÓÙá;ìl;Û³¦ ô;²e­³20Ï¿ðÃúO²õ?æ[´\`y_<-¼±#ü;ÛÎv¦í+þ·TYK>eËßKÉ3xAb [zøwùßtòïl;Ûs­ ÆÍké©,K*ÆÿyS8Ñ¬qô¥ò	:^> ÿÅßÙv¶ç\0
áõ?Fðàçyþî/WØúßüýáßÙv¶³V ¡û¯âFQÿçþãD3,üøº9ÿ4Ã¤úâ'º³ýÚ¾Zù}Iÿ1¶üÈ>Í£wj;ÖgÛÙ¾Ì-z)	½1©É<P.Ñ'[wgÛÙÎuàåBÕMD§ÊMöùOÑçËû%IfGøw¶íU Èñ#Í×4î( {üNª¿ÂTPî;26fgïlçªÀùÆÒ­Å}ô@qWúIzË^À-Çv­{Uxt2É¾îl;ÛW¶ÙðÿÃPøüIr.þ3tß£KìEôzw1tYì(íÅ þêß$Û&õ»~>õÏ,üHè9þÏ°ðß/Â¸ýç¶ðû§ÿxjv®³/£_Jõ£Ùqv¶+8]øê½'ûüV|~ÀþûÎ]á7_ðwxTjt}9cv ÿÎvîÅ °¿!>ÿAýwË¼jÒ?ßSnÞHç)ZóÙÝßÙÎ­Âþ(Àþð7ÎuØ7QïÓ«Ü+hÿðïl/%p&ÿLï©åwÃßýCËË°ÿìv÷]~HÚkvÑ&ûý;Â¿³½¤\g
úÃþ[òt¨<çaÿ¸"x_Ò+ÜU4iV ;Ög;b Ûóüç¼ð?ôß DbÎÖÿRº^e/¤UïÿÎvî(qÿ	ø§ì§ð?.MÁ#Q¥+¨ë)¤üv¶íP Û`?,ÿ¹í÷töÝ¼}¿ßÿãÇÖ[¬
2qÜ%²DôÁÎ¶³=ë}!¤$Zþ/+Â?nÑ§@FÞÊú§µç
ëâ­.ÑÒº~%cÈ_xm¶øçC?FïÉíí%  Ôò[±üÿ ÿzªo\Ð¿¼}LÉJ Æp¨!êÆDÇOñPXEQLEÑ¦V¶IÓ±;]ø#Ç !ú²ÀÙ\óã½csÎeevÀóûÁðì	¦úÌ~¾òCEvìOý	¾}V 'zD[Wfc*³Ýsò	Ó¢Zôÿþ¬¯ßá÷3n¿´®ëB/oÙ`8vðÏ[ûü~iÀ~óZË³ÞJôê
Ñô~
þ?ÄÒ\Ñá(ØéwtìÔ=ôØêQª'ÛG7æ^JÔéó×ì5Æm÷ô´÷àãDii=)hÙ3BñÉ]Áe£X	ª"ûíF±Ñ2Â¡â±Üèëç.xd@YxÝa×«qËÅ¿s¸f&8nüZ^ mwÀW.üÉÞû%zP`ÿKFøÛJ `ÕùI°ð¯2Øìj*Õô)koQÅh÷ÕmÏ°"0ÃéùLý°¿©&g§Ô´×RDý"§»æYA5='%	"¨ÛA`4lYâêÍÍÞ×ÐÎFÛÐêQCUv£²ºa?ÉÐKD·TcþIùç<×kæ-0Á_g´Õà®2tñ¤¡²fhªjhÏn¢]|Õ%D^ù÷¬®*gË Î½f¢çZøÇ¹ý^:Âÿ|Ù4ø^Õð=DíbTÀ
```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/commendPost
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 8
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3
```
**响应 200**:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "a9109d73-a30c-4cd3-8a5f-e71e79431e40"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/commendFollow
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/commendFollow
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": [
    {
      "isFollow": false,
      "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261211/c466c6b6025b4b749cdba847911c633020261211.png",
      "userId": "10**01",
      "userName": "鸣潮",
      "userSign": "鸣潮往复 文明不屈"
    },
    {
      "isFollow": false,
      "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/headCode/hetun.jpg",
      "userId": "10**02",
      "userName": "在**豚",
      "userSign": "可爱鱼界毕加索 无毒无害超美味！"
    },
    {
      "isFollow": false,
      "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/headCode/akishu.png",
      "userId": "10**95",
      "userName": "哒**站",
      "userSign": "呜呜物流旗下情报站，欢迎漂泊者来玩！"
    },
    {
      "isFollow": false,
      "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/offical/zhoubian02.png",
      "userId": "10**01",
      "userName": "库**边",
      "userSign": "线下门店：@库洛文具店"
    }
  ],
  "msg": "请求成功",
  "success": true,
  "traceId": "ced4688d-5c1b-4bf9-94bc-e89f7a8168e1"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/commendSkip
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/commendSkip
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 24
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "gameId": 3,
    "skipContent": "10",
    "skipType": 1
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "d763fa20-e398-4553-8be5-0c61352001f9"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/gold/getTotalGold
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/gold/getTotalGold
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 0
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "goldNum": 3130
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "376c4a50-dead-4334-8e2e-b6b563007fef"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/queryRecordV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/queryRecordV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": [
    {
      "goodsId": "2",
      "goodsName": "贝币",
      "goodsNum": 8000,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125590734.png",
      "orderCode": "1582508387153043456",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:21",
      "type": 1
    },
    {
      "goodsId": "3",
      "goodsName": "星声",
      "goodsNum": 20,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125228687.png",
      "orderCode": "1582508369524359168",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:16",
      "type": 1
    },
    {
      "goodsId": "43020002",
      "goodsName": "中级能源核心",
      "goodsNum": 2,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125579631.png",
      "orderCode": "1582508356245217280",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:13",
      "type": 1
    },
    {
      "goodsId": "43010002",
      "goodsName": "中级共鸣促剂",
      "goodsNum": 2,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125498177.png",
      "orderCode": "1582508323843592192",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:05",
      "type": 0
    }
  ],
  "msg": "请求成功",
  "success": true,
  "traceId": "88e26dd0-4ee9-428c-abd4-7ff02868647f"
}
```

======================================================================
## OPTIONS https://api.kurobbs.com/encourage/signIn/v2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: devcode,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应 200**:
```json

```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/v2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 95
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43&reqMonth=12
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "todayList": [
      {
        "goodsId": 36000002,
        "goodsNum": 1,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/22b5394c3f5a43f49869e6388e83339720260922.png",
        "type": 0
      }
    ],
    "tomorrowList": [
      {
        "goodsId": 43010002,
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png",
        "type": 0
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "7bb918df-8b48-451a-9ba3-7575f548c391"
}
```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/initSignInV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "disposableGoodsList": [],
    "eventEndTimes": "2026-12-31 23:59:59",
    "eventStartTimes": "2026-12-01 00:00:00",
    "expendGold": 200,
    "expendNum": 3,
    "isSigIn": true,
    "nowServerTimes": "2026-12-16 11:07:50",
    "omissionNnm": 11,
    "openNotifica": false,
    "redirectContent": "taskCenter",
    "redirectText": "任务中心",
    "redirectType": 2,
    "repleNum": 3,
    "sigInNum": 5,
    "signInGoodsConfigs": [
      {
        "goodsId": 43010002,
        "goodsName": "中级共鸣促剂",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png",
        "id": 2666,
        "isGain": false,
        "serialNum": 0,
        "signId": 80
      },
      {
        "goodsId": 43020002,
        "goodsName": "中级能源核心",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78c4b4496ae24e43a6bc014985a9f11420260922.png",
        "id": 2667,
        "isGain": false,
        "serialNum": 1,
        "signId": 80
      },
      {
        "goodsId": 3,
        "goodsName": "星声",
        "goodsNum": 20,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/288a1dbbeac04e4fa64435216c71880720260922.png",
        "id": 2668,
        "isGain": false,
        "serialNum": 2,
        "signId": 80
      },
      {
        "goodsId": 2,
        "goodsName": "贝币",
        "goodsNum": 8000,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78cc79029e6d44be984eef2645b1561320260922.png",
        "id": 2669,
        "isGain": false,
        "serialNum": 3,
        "signId": 80
      },
      {
        "goodsId": 36000002,
        "goodsName": "中级密音筒",
        "goodsNum": 1,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/22b5394c3f5a43f49869e6388e83339720260922.png",
        "id": 2670,
        "isGain": false,
        "serialNum": 4,
        "signId": 80
      },
      {
        "goodsId": 43010002,
        "goodsName": "中级共鸣促剂",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/6e7ec8581a2940f5ba2d434a88a481aa20260922.png",
        "id": 2671,
        "isGain": false,
        "serialNum": 5,
        "signId": 80
      },
      {
        "goodsId": 3,
        "goodsName": "星声",
        "goodsNum": 20,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/288a1dbbeac04e4fa64435216c71880720260922.png",
        "id": 2672,
        "isGain": false,
        "serialNum": 6,
        "signId": 80
      },
      {
        "goodsId": 43020002,
        "goodsName": "中级能源核心",
        "goodsNum": 2,
        "goodsUrl": "https://prod-alicdn-community.kurobbs.com/signInIcon/78c4b4496ae24e43a6bc014985a9f11420260922.png",
        "id": 2673,
        "isGain": false,
        "serialNum": 7,
        "signId": 80
      },
      {
        "goodsId": 2,
        "goodsName": "贝币",
        "goodsNum": 8
```

======================================================================
## POST https://api.kurobbs.com/encourage/signIn/queryRecordV2
_来源: H5/WebView  UA: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHT_

**请求头**（省略 cookie）:
```
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**请求体**:
```
gameId=3&serverId=76402e5b20be2c39f095a152090afddc&roleId=10**28&userId=25**43
```
**响应 200**:
```json
{
  "code": 200,
  "data": [
    {
      "goodsId": "36000002",
      "goodsName": "中级密音筒",
      "goodsNum": 1,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125571048.png",
      "orderCode": "1582715876475371520",
      "sendState": false,
      "sendStateV2": 0,
      "sigInDate": "2026-12-16 11:07:50",
      "type": 0
    },
    {
      "goodsId": "2",
      "goodsName": "贝币",
      "goodsNum": 8000,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125590734.png",
      "orderCode": "1582508387153043456",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:21",
      "type": 1
    },
    {
      "goodsId": "3",
      "goodsName": "星声",
      "goodsNum": 20,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125228687.png",
      "orderCode": "1582508369524359168",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:16",
      "type": 1
    },
    {
      "goodsId": "43020002",
      "goodsName": "中级能源核心",
      "goodsNum": 2,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125579631.png",
      "orderCode": "1582508356245217280",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:13",
      "type": 1
    },
    {
      "goodsId": "43010002",
      "goodsName": "中级共鸣促剂",
      "goodsNum": 2,
      "goodsUrl": "https://web-static.kurobbs.com/adminConfig/68/goods_icon/1724125498177.png",
      "orderCode": "1582508323843592192",
      "sendState": true,
      "sendStateV2": 1,
      "sigInDate": "2026-12-15 21:23:05",
      "type": 0
    }
  ],
  "msg": "请求成功",
  "success": true,
  "traceId": "060171d1-b5bc-4c83-b706-ebe2cfeb707b"
}
```

======================================================================
## POST https://api.kurobbs.com/user/signIn/info
_来源: native  UA: okhttp/3.11.0_

**请求头**（省略 cookie）:
```
devCode: 79075B2FABC11514D9388E3D2C1928B791D628CA
ip: 10.0.2.15
source: android
version: 4.0.0
versionCode: 40000
token: <REDACTED_TOKEN>
osVersion: 35
distinct_id: 98357b3c-54df-4444-abde-eec1d0b99a44
countryCode: US
model: V**A
lang: zh-Hant
channelId: 6
Content-Type: application/x-www-form-urlencoded
Content-Length: 8
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
User-Agent: okhttp/3.11.0
```
**请求体**:
```
gameId=2
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "continueDays": 1,
    "hasSignIn": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "37252212-bfa6-4e4d-a153-707edc2804fc"
}
```

======================================================================
## POST https://api.kurobbs.com/user/signIn
_来源: native  UA: okhttp/3.11.0_

**请求头**（省略 cookie）:
```
devCode: 79075B2FABC11514D9388E3D2C1928B791D628CA
ip: 10.0.2.15
source: android
version: 4.0.0
versionCode: 40000
token: <REDACTED_TOKEN>
osVersion: 35
distinct_id: 98357b3c-54df-4444-abde-eec1d0b99a44
countryCode: US
model: V**A
lang: zh-Hant
channelId: 6
Content-Type: application/x-www-form-urlencoded
Content-Length: 21
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
User-Agent: okhttp/3.11.0
```
**请求体**:
```
gameId=2&geeTestData=
```
**响应 200**:
```json
{
  "code": 200,
  "data": {
    "continueDays": 2,
    "gainVoList": [
      {
        "gainTyp": 2,
        "gainValue": 30
      }
    ],
    "geeTest": false,
    "totalSignInDay": 46
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "41c5c86d-d9ed-465b-9da7-d96d3126a711"
}
```
