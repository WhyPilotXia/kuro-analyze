# 库街区主流程抓包（脱敏版）

> 来源：库街区主流程抓包.saz（Fiddler Classic）。仅收录 api.kurobbs.com 会话。
> 已脱敏：JWT token -> `<REDACTED_TOKEN>`，手机号 -> `<REDACTED_PHONE>`，UID/用户名/设备型号 -> 中间`**`。
> 共收录 361 个会话。


======================================================================
## 会话 002
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 5A CE AC DD 1E E6 7B 83 73 EF CB 7E F2 53 47 E6 9C BD 65 9D 8C 6D 97 10 FC 1F 83 F2 D8 D3 EA BA
"Time": 2087/11/8 8:29:14
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY13
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 003
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 03 6F D4 60 63 13 D3 D5 39 DC A1 B9 65 04 E6 20 9A DA A0 1E 33 D3 5D B2 1F 0E 8C 68 5B E0 C5 F1
"Time": 2021/6/24 19:39:47
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY1
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 005
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 28 E4 03 7E B8 9D 36 43 A3 8C C5 05 6B E9 A9 8B 9A CB 29 3C AA 00 AC BF 4A 3F 7A DB CB 1A 6C 9C
"Time": 2036/12/30 1:23:52
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY1
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 006
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 05 30 E4 0A D1 15 15 44 2E 25 EB 78 F3 7E 39 7D 73 4A E3 9C B3 FA 55 D6 AC E3 07 BD D4 44 36 B4
"Time": 1975/10/17 5:24:21
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY1
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 007
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 35 39 6D A8 FE 69 20 02 6E DA 5F 2A B3 A8 26 B3 A3 32 C1 06 06 67 F0 42 C3 E9 CF 99 7B 96 56 5D
"Time": 2059/7/18 13:05:57
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY1
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 009
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: CA 1E 97 CC F1 5B 30 99 EC BF 32 CD 9C 32 B2 C7 38 C0 92 E3 82 A4 14 7D E9 E1 7F FC 86 93 71 BD
"Time": 2078/10/8 19:58:02
SessionID: empty
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WITH_CHACHA20_POLY1
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 010
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "c9efe0a9-c463-4700-bf46-76b7dae64fa1"
}
```

======================================================================
## 会话 011
**请求**:
```
POST https://api.kurobbs.com/forum/list HTTP/1.1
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
Content-Length: 94
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0

forumId=9&gameId=3&pageIndex=1&pageSize=20&searchType=3&timeType=0&topicId=0&needToolCard=true
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "group": "recommend_b01b",
    "hasNext": 1,
    "hotTopics": [],
    "postList": [
      {
        "browseCount": "1137",
        "commentCount": 7,
        "coverImages": [
          {
            "imgHeight": 1080,
            "imgWidth": 1920,
            "index": 0,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/8e7381517f744784b19f97c29d7e350d20261213.jpeg"
          }
        ],
        "createTimestamp": "1797167196000",
        "gameForumId": 12,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 2,
        "identifyNames": "攻略作者",
        "imgContent": [],
        "imgCount": 0,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 1426,
        "newIdentifyNames": [
          "攻略作者"
        ],
        "postContent": "",
        "postId": "1581779399318937600",
        "postTitle": "【鸣潮】3.5纪闻任务/动能投射装置/成就：一个测试工程师走进..",
        "postType": 2,
        "reviewStatus": 1,
        "showTime": "12-13",
        "topicList": [
          {
            "postId": "1581779399318937600",
            "topicId": 435,
            "topicName": "莉莉"
          },
          {
            "postId": "1581779399318937600",
            "topicId": 440,
            "topicName": "旧梦凋零的百合"
          },
          {
            "postId": "1581779399318937600",
            "topicId": 441,
            "topicName": "3.8版本攻略"
          }
        ],
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
        "userId": "30**29",
        "userLevel": 0,
        "userName": "奥**年",
        "videoId": "80a48697f6f571f18116f7e7e5580102"
      },
      {
        "browseCount": "5160",
        "commentCount": 28,
        "createTimestamp": "1797006876000",
        "gameForumId": 11,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 2,
        "identifyNames": "同人画师",
        "imgContent": [
          {
            "imgHeight": 4678,
            "imgWidth": 2480,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg"
          }
        ],
        "imgCount": 1,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 3329,
        "newIdentifyNames": [
          "同人画师"
        ],
        "postContent": "[{\"imgWidth\":0,\"children\":[{\"type\":1,\"content\":\"这次放了三只\",\"target\":\"\"}],\"imgHeight\":0,\"contentType\":1,\"content\":\"这次放了三只\"}]",
        "postId": "1581106967995846656",
        "postTitle": "你是",
        "postType": 1,
        "reviewStatus": 1,
        "showTime": "12-12",
        "topicList": [
          {
            "postId": "1581106967995846656",
            "topicId": 290,
         
```

======================================================================
## 会话 012
**请求**:
```
POST https://api.kurobbs.com/forum/getBannerList HTTP/1.1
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
Content-Length: 18
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0

forumId=0&gameId=3
```
**响应** `HTTP/1.1 200 OK`:
```json
b88
{"code":200,"data":[{"appForce":false,"bannerType":1,"contentType":1,"gameId":3,"h5Url":"","id":2587,"isNeedToken":1,"msg":"《鸣潮：永明的烬焰》PV｜Time to Dream","name":"4.0OP","param":{"postId":"1580904425705803776"},"postId":"1580904425705803776","postTitle":"《鸣潮：永明的烬焰》PV｜Time to Dream","sourceType":2,"toAppAndroid":"com.kuro.time.home.ui.activity.PostDetailActivity","toAppIOS":"page=openbox://home/post/postDetail&postId=1580904425705803776","url":"https://prod-alicdn-community.kurobbs.com/window/399b68ca09ec4c19943cd43c2de2375d20261211.png"},{"appForce":false,"bannerType":1,"contentType":1,"gameId":3,"h5Url":"","id":2588,"isNeedToken":1,"msg":"《鸣潮》版本前瞻 | 4.0版本内容前瞻","name":"4.0前瞻长图","param":{"postId":"1580965852647227392"},"postId":"1580965852647227392","postTitle":"《鸣潮》版本前瞻 | 4.0版本内容前瞻","sourceType":2,"toAppAndroid":"com.kuro.time.home.ui.activity.PostDetailActivity","toAppIOS":"page=openbox://home/post/postDetail&postId=1580965852647227392","url":"https://prod-alicdn-community.kurobbs.com/window/61f17755f9c84e1aa7bd688f5b4758fd20261211.jpeg"},{"appForce":false,"bannerType":1,"contentType":1,"gameId":3,"h5Url":"","id":2564,"isNeedToken":1,"msg":"档案回顾 | 苍翎响远音——秧秧·玄翎","name":"秧秧复刻长图","param":{"postId":"1574392301280690176"},"postId":"1574392301280690176","postTitle":"档案回顾 | 苍翎响远音——秧秧·玄翎","sourceType":2,"toAppAndroid":"com.kuro.time.home.ui.activity.PostDetailActivity","toAppIOS":"page=openbox://home/post/postDetail&postId=1574392301280690176","url":"https://prod-alicdn-community.kurobbs.com/window/0f8039c3606844bfb979181593b1160120261130.jpg"},{"appForce":false,"bannerType":1,"contentType":1,"gameId":3,"h5Url":"","id":2565,"isNeedToken":1,"msg":"档案回顾 | 宴江山——穗穗","name":"穗穗复刻长图","param":{"postId":"1574393529410326528"},"postId":"1574393529410326528","postTitle":"档案回顾 | 宴江山——穗穗","sourceType":2,"toAppAndroid":"com.kuro.time.home.ui.activity.PostDetailActivity","toAppIOS":"page=openbox://home/post/postDetail&postId=1574393529410326528","url":"https://prod-alicdn-community.kurobbs.com/window/7562980110344d2e9dc3d9b2b392e75320261130.jpg"},{"appForce":false,"bannerType":1,"contentType":1,"gameId":3,"h5Url":"","id":2566,"isNeedToken":1,"msg":"《鸣潮》3.8版本近期活动汇总","name":"下半活动长图","param":{"postId":"1574794063759028224"},"postId":"1574794063759028224","postTitle":"《鸣潮》3.8版本近期活动汇总","sourceType":2,"toAppAndroid":"com.kuro.time.home.ui.activity.PostDetailActivity","toAppIOS":"page=openbox://home/post/postDetail&postId=1574794063759028224","url":"https://prod-alicdn-community.kurobbs.com/window/63cd225746ad472d8706e676eb1f744720261130.jpeg"}],"msg":"请求成功","success":true,"traceId":"a39d3511-8e29-462f-9464-f9aa1da85078"}
0


```

======================================================================
## 会话 013
**请求**:
```
GET https://api.kurobbs.com/config/version/queryVersion HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
27e
{"code":200,"data":{"backupDownloadUrl":"https://prod-volcdn-community.kurobbs.com/apk/93a5b9b3bd3445dd94c27b6894a22ccf20261203.apk?auth_key=1797394313-39867327aad840b69818c1baf6d76a10-0-b9c660bf7d68aef1734e69af6aff5d61","downloadUrl":"https://prod-alicdn-community.kurobbs.com/apk/93a5b9b3bd3445dd94c27b6894a22ccf20261203.apk?auth_key=1797394313-856ad6d9a7f4478ab6eddef37797cfcc-0-b8eddd538b655a4e38bd00070f8d6353","forceType":2,"hasNewerVersion":false,"md5":"","versionDesc":"1.新增游戏版区\n2.修复了一些已知问题","versionNum":"4.0.0"},"msg":"请求成功","success":true,"traceId":"3e1c6416-6daa-4d37-adfa-fc9d74d7b72b"}
0


```

======================================================================
## 会话 014
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
6d
{"code":200,"data":true,"msg":"请求成功","success":true,"traceId":"97fd670e-27c6-4b62-b1e8-1d3715be6773"}
0


```

======================================================================
## 会话 015
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 2A 6C 0F 7C 45 7C FE A9 7E 89 60 AB 3D 9C 2E D7 7A D7 41 54 CF 01 D0 34 E4 D1 4D 88 5B 3B 14 B7
"Time": 2035/12/16 10:38:34
SessionID: 3A D2 74 24 52 FE 22 8C 85 41 18 65 10 0F 0D F0 6B C8 CC 72 DB 13 C0 60 AD FF 85 16 EF 89 6A 66
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
	key_share	00 24 00 1D 00 20 FF A4 39 75 D0 C4 BF 36 2F B5 D6 B7 33 9B 81 9B 40 00 68 A8 22 1B 35 B2 0F 83 1A 36 A8 DA 15 0A
	psk_key_exchange_modes	01 
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 016
**请求**:
```
POST https://api.kurobbs.com/user/notice/unReadCount HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
de
{"code":200,"data":{"dynamicCount":0,"hasNewDynamic":false,"hasNewHead":false,"haveNewNotice":true,"newMineCount":0,"newNoticeCount":52},"msg":"请求成功","success":true,"traceId":"d656e484-c6de-40be-93fa-1b9a701204d2"}
0


```

======================================================================
## 会话 017
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/window/399b68ca09ec4c19943cd43c2de2375d20261211.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  +   P�^�   	pHYs     ��   IDATx�\�Y�m�q�~�s��#�t��mq�{A$�ɔR�&Օ,��T�P���)��2+S�����dٰI$D�-@ �����ל��0|�8)JL����Zs�>|��7�������DB�����x3�4 �Iz`dv��	2�0�l$<�0##�tpc�[c�d�����`� p�+I�l�فF2I��>��=������;�no9�Ϝo�9�p���ts��'�����Н�C���ya�.����~ٹ�p�p�����_��s���������:	4O&s�;fF̤� q#IH��h���$��؈t����0'خ�3�шܡ;�o��8o�70�IǼ�>��H2��&$�m��"/�9-O�M��F�5��91k�%Fa4�鉇1�Ķ>�`�s�`�c3HK�s�W�Ɔ��2Ic��b@l�IO}�`��`���0K2���a�`^��d&�묑�5A��e���Og� �X:c:ޯ�mc����dt,�w��Н��u~��5��h��a3�"�����b�>����{��'�0���C7��������q����A��${c�	�F�DBf�r$_�F���f�F�	ÙnIFb��f���q�`z��e�6�Sw�H�y�x</Ķ>&�)�v��q�w.�{�N�x�W�^Ѽ�x����ۓ�L���`�\�$�1�d��r!Z������$hL,oq �+��3A'�_��&�͒�F���AL�N�N�+�oϸh���1w�y��N�+��ƽ'781�d���{�휽�l�A�����'���u�#��2v,&��'F�9u�^�d;�i4P\�zϖx�L�H2�N�����F�����D�d�I���9�>�~�0�4N;�F�� ZҸc�3����m`���'���b�yŭA0p����c�dm����;��D�3c`W��=�������Vwlzo�����a���hx3Z7}.�n�ָ�y������S�}��x�6�͉��s[kʕ�X0�hS?/3 �4g������������+��'�_~�ë������c}�L�nk`�$��$��Ә	� C��L��o^9݋lxK�A�s��,-0R�/-��w�D&��+|b$���po:8x��i��#�7�äa`�M}�����=����di���@�� s��$F�Ϩ��\��S���wX虛a��� B�'1a&���	��,	hZB��A�70�$1s,��ĭ��3>���B��2K�Z�;�@�6�%1����Q�O9�"� ��	Db�Q�&��u�o��H=G��<��s���:d�r��|W���a-u<1�	=%��4�s�3nX:Q�ZŅ����}{�z��d$N����4 	v�UL�:�g��ɜ:�D&��B�dN,���;� ӻ1&�Mx�ꝣ�i�� ͱ��i�>k�Ťc�s�L8b����� �NF(o��i��L�ޛ��$��0l�|��l�HiGH�Io�[�4�,���Ys�~}ŷ�����|�?�����c2�ii�n�'f|B&�w ��z�����y���l�o��.��O�<��s������3�s@:ޚ���̝A*�E�==�da&��y�NuS���������ݛ��8:�1hC�5�������������������_��W_s�'n������W\���$0s�$*��.�#��S�g��11��-g�<p~d&�Y��qfD��<p59�p�;����ɜ�g�;X�������?��������q���N�d��-�\�î�v��7�y��3ñ����s``�8�5�͘�i�:��0ZWΉ0^<{�O��/��������䣏�����ӟ��o�y���%3.����ō��V�ȡLCkxN&^p1�ye�aƅ9/��A�k�>���������#w'�;����[/�d~�g0�����7k���X��F32�fS5.Nd(�X�=护�Hai�U�d�o�I��Ĝ�5z�����+|r;���n��x뜣�?�������y��k����3l�8��!���o�����O�c���g���vz���I�0��$B��u��Ͽ��e����w>����������?�ə��]�d�����n�ѹ��0�s��N��l��f#���7^��Ĉ�������_����w�c����_���=d�'�Ea	�Lf�n�&���8kf'cWޜc����[6�Y?����Q�&f&^�����b�a�̍	XLN����0��?����;o<�;����}ȏ~�S~���!��W�Ik�;��3�k�$#r�,V=j�*�]	oܔSGBΤ1�y��]N#��u�SƘ�z�K#���:OQ�GTL�^�u�<�z���7ܿ��}�G����s{�%R�7�
q26fL�]i��Ƙx:#&#�'w���������������˯8��X:�{^�z`�;9�:�9ŏ,<9���'Y���3���˭ja �y�x�X�{���딷�]y�5a�N6D��1\���&
g��M�9M��lSL��$
��Qǅ	/@��-37*&�W��<g<b��.n���Zn��9N�=�����D��<V�R<��u<'X�od��U�`Q�n�����Nʿ�¼N�E���I(��8+|��U����C?K��pɜ�9��9t���uL�uܣ⺓l:k���N�LX ��0c\���i:��L�9�nX�ޥo�q����XQӻ��i�����[/��HG	>��\X�_d*� h����l��I"��?Q�R@�^8΢�,�� `6�˱@z��Zi:����wRk��;��t�`�{���z���������=�
���xT��L����:�E�z%2񖘝 k��Ȯ���u<�'	��B����z���m4�^��w��i8	
�����T��Qr
{$��3˄U��wEI�	�C��:C8Ѫ1a�ά���~�u��c��Lz�͛@�u��OR/�J��$�� m�1��Fk�L�D�	��v��TX�!2�������&�vA�g'1�;d�-�K$A��E
�"��
```

======================================================================
## 会话 018
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: D3 FE 0C 1D 62 51 4F 94 30 61 CE 19 E7 9D AD 72 0A 04 A2 BE 14 9E 57 AD F6 03 D8 7A C3 90 E2 67
"Time": 1985/6/12 10:22:11
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_W
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 019
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 81 60 4B 5A 4D BC 98 E7 89 FE C3 ED A6 A5 82 F3 C4 93 57 D2 39 C6 8A EB EF CA 79 39 45 F9 55 FA
"Time": 2018/1/2 18:35:45
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WI
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 020
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 13 BA F9 39 2F 59 11 8F EE 55 51 87 0A 0F 4F F1 8C 40 42 83 1D ED 64 2F 77 4C 54 0D C8 8E 47 5F
"Time": 2000/10/28 1:23:31
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_W
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 021
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: C4 90 F3 DE F0 C2 63 66 D2 F4 73 B1 C9 B1 9A EF 5B 94 4B C8 E6 81 B2 E0 35 7E 4E 71 FA 2E EE EF
"Time": 2088/7/13 4:57:40
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WI
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 022
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 80 2D DE 85 B9 FC 3F 1E 1B B1 61 02 0B FF F3 29 3D 33 FA 32 EC 95 33 BB A4 81 3D 8E C7 60 4F 39
"Time": 2041/3/3 21:32:48
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_WI
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 023
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: BC 7D 29 D8 F3 D6 26 A2 24 96 82 5B 11 85 70 EC E8 DE 6A 7C 8A B5 F0 3B A8 F0 5E 28 69 17 7C 93
"Time": 2084/12/2 20:17:00
SessionID: empty
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
	[C030]	TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
	[CCA8]	TLS_ECDHE_RSA_W
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 024
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/5c7085c2551d464ebc97722dc8a3ac5020261212.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��               ��              ��    ��W-UZ��BH��+U��kQ�M��yý�W�<���K������􇜘9K�4%�y1��;f��)
�����G?5��sB��9=(^�3(9DI�glv.��#ZGf�YҦo�F��F�3f�?w�������je�؝�г"6�`�>y����lC�{nm&@�)���=��nx���3��N�J�i��o?�4Xe��喌Tehhi�k��h��a7�H/j��[s~a�*��洏���������΢ܷ���zx�7S��}���z<��s��/{%�7H"�p��H�hG(��o?ҋWG2Z(�\�ony����Nu�Vj���%�˧�L�lJ�x
�v��Ç9�,�:zP�sf���a1zI��V6�.�vD9š̫�>��U���!���y�����%N�OE�2Խ���h����I�w.�G�/nPs�N��;���Kc�9g�i�"P����1�˄s���B�2��׫�Y*�
�3�<L�j5�-g>�StL���Au�:(�J���z_���o�D�ۣ�\J؉h�A�YoU�_j��-
���֩5`$�!`<`sk侩�����o/�f1��F5!~y���4�a�sYXN��g��k�`e��u�_\�*�m���5�̣5��e�b��;�e~t��5�;1g�;)�PV�vd}{3����U ��.��<�M��'�rZ�X
�źn����hc�_���𧢛��;y��� V���;�����	g�ż���H��s�T熔zH�6B�%XB�~�*9�R7$j1A�ej	��ukuH��'�B�C�]�:Z��˲{@(��!�}GZ�&ԙ���!(?�Cʱ�Ϋ|�u���m��]��h�2�^Y�����)�g2�yV9�X����Uy2�V{8����SI*�5���j�_g�ã!�Sl����Z��� ��yg�s�:�e��-W��PauL[�D�trIՄ=%�k����{v��쌮�>{\���d~�ҙ�6�!�����L����st��Q�eU�Pp�� $�=&!���L%E�"dj��Wa,��9�y:p,T�S}�S	]P	z_�zG>�	M�ƃM�iL�Mh��
|g��6^�lH¸�g��-��mS���8wGټ����lR���F���f�n���堻"&�[��A$i;PEz[�(�@�Z*����nvָ�x^ot��L<���F TDaoI�_L��D��Q�FQ^ea������d,�ӏ��?N&LѠ�خ��}��7E�A���H՚K�X�/Ht���Q�RK���Jɓ������&B���(�T�����غF������
�b�!�1<[�OK��0֕��A�Q���h��#��:\�u��e�%�k}���F�7�9l�^��ԹN�(>ii�R�Y����ծK<�y�9��W�܆$
��'��Me�+1bO@�>�� 8ӛ�MgS��\�-�������m3\��poO��S$\��J���gZY�����4��}.`d�p8�wM����X��
o��b�b����j7��)b����Kty��A���'�r�-����pI k���+[s�cHߞ���.;�҉���G:Z39�n�i�"�e+J�4z<"�Zi*��'�&�}Z�H�*��u#�9�*�7OR'+	���I���(
�&�] �����F�h1z��6�;�މ�{���>�����o�>��x֛I�?�v��A��d�s�o:�o[¬Vʹ�[��3�K:n>���"�,��ąZ��ma����Pلo�J����j���*::R �\�H74�M-������j't��0���t}r���iL�'~�#*fh�Lͽ1� �z᧨1��/Fe�%���n>�zLJM�V��}��;��UDP��7-?a6��Q�y�b#5JP�Ұ+���cb�!��~
��&\}�[Iz�uI.�j�o�J�Y��;Rဓ*���4�U4YAi�����#IM���vKV
��'Sm6�V�d�
�Ybf�z��\0���=h�� >{DS�u��Y6�wY@��|y.�k�JC�+Ǟ�[(G-���,T���H�&���4��vX��\g;MI�ڍT"�NN�%4S	�6̀M�" �r�]),���Nfm�NEpZUO,�734�F}�*Bn:z.}�&�?p��0Iy��qt�:�aN���j�Hn��s�����m3*3�e�%��G"��w7���m�z朜ղ�-MB�#I�
͵D,,�;·[�M5Ye�-$�I�eN��T�H��^��Yl4!�����EB�fD�{��k0����
j7�^��T��Й;��Pe�ҭӨV��a]�+5_��H��E�B��=9�]��8����iQ
�h'r18}��?�P��s��ܜ�*p��Pr���G��o�PO��$F�r#F��&�Z24g6����#DGr��� 0     !"134 #$205ABC%P��  �Z�}O��M X�Q�Z��A��*z�l��c�\h�(�f�Y�f���	����*��s�.����������y��'�(�Ǉ�c�'���3�}4b�c�t�x���NO9|X��2��o���J�Z� �Ă���[��o��yɌ'o�Nu;��g���<�9��[/n�2��s^�9�!r�%Eo�Z'�i��|V��Z'�h��|[Qg*~�m���!�]����Ջ(��eO	�q��YY7v.7�����V�'��ĸ����q�h1�C[�t6O��#K�ձ��UTJ�����#&���'w!���#��6�!7��F����������-�����[+���v;�D�n�f6�1�Ν��l�[:W��6�k��mh+f<Jѝ�:�6�][����W��ʡ�ȰWM�!��~K>B
```

======================================================================
## 会话 025
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/newHead/aki/yinlin.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   ��ߊ   tEXtSoftware Adobe ImageReadyq�e<  �iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop 24.0 (Windows)" xmp:CreateDate="2024-05-29T18:11:08+08:00" xmp:ModifyDate="2024-05-31T16:53:44+08:00" xmp:MetadataDate="2024-05-31T16:53:44+08:00" dc:format="image/png" xmpMM:InstanceID="xmp.iid:4927AA811F2B11EFB9D99820E3DCB252" xmpMM:DocumentID="xmp.did:4927AA821F2B11EFB9D99820E3DCB252"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:4927AA7F1F2B11EFB9D99820E3DCB252" stRef:documentID="xmp.did:4927AA801F2B11EFB9D99820E3DCB252"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>*�}� ��IDATx��	�gu.�����M�>�틵ؖ�M�w������@n0�H�H��I�<�@r!��� a��w�Z,k�f4�}��}����|U=ӒG�H�,���yjz����o9�y�w��$4ʒ�˥`�PH� i9x�ndTQ�7�C&[@4A*�ErzN�6�
î���"hW1I�)6�e�DT��QrJ�K6�)
�v�.
�4��k�����Y��������ɉ
t͎��7���$#�������!�T1EY����}��$C��hyvY���DbjA�?�!�gg�ieT�.�y��UD�!d�tF4��=H�� i+ ��J��:Ӏ�/b�;�H�`���a����	�z6��C�\�Ꭓ�[$���, k�*�jȃ\��l�IU�H�bb2�hI��ed��u�����t��P�\���B!4wt�k�����l�M5)��1�j��P�՗����5k���?������3����(f����]���N�x�(l�
�m���`b�:�%���=ؿ�(��1Z��l�����G};�M��s�ۍ� nknœ�"~6>����#���ĉ��|9Hd2P\.8�SS4��?{zz0M���bP�����himE�>�~t���%	=�D��*��R	n�[��N�*�(S��w�p��M
zv݋_5z�6j;>�������t�����pC<����>�2�x+lv'P�Ŝ*̎a.�C1�4��Ut�"�%��9�҂"x^�l�r�ޕc�����
�7Nu(�s����eѱy+꯬MB>�|�z�]��矣�U��r�g�b�:���Lc>G�5�@��>j�M4�龯�B�Ѵ������׮�-��/���yo�4`�o�[�?$y� y;6���L��{\�O���?��ۋ;H���|�ej��ǋ.�Ćhm.79�j[�Z����&��s:2��;����sr�%鬧��n�Fi�Fym� �g��qg"�
�� ��Š�i������2)\j�����U{c���R������ ����U�%"Q��D�IUH�"嬅��?Aħ����T�E�*!I�Z����.�Ⲥ~l�Fi�Fi��va֪�����5�&g�n]&�F�fۺO7Z��Bf+D>�ds[qt:/D��g�@$�f�/�r�#�F�T��
�&,Rn��t�0�z�ۃY��nc��LVJ�U+5y�6����Nz+5 �Q�Q�Q 7W�P�gc1�N[r�˚�WM�|���)�F޳�\a���ufΥl;
�"�6��/��I��,FU#P�W�$e'�ˢHWq:��*pJ;q��y�����3�
�g}iq4�w%�c��Q�QE���t�X2��^6i_�,��p������2�K ��H�d2�=g��9��S�
l^Z�IL�.�Փ��Eb��.X�L�H�هd1�Gh:�<�v�P
L�t7� ��i�*S]_��Q��E2M������q�j9/��&�jM�r�X:�ݳY|�X�������ː��T'�����٫�n7d�F��"P��Ÿ�	�21�b����pʝN��
��Xx����m�k�Um��|���IcV�V�%�h'��U�y�|*1z;;ϱr$�N�:wF^��B���|�{@o�Fi��/Ң�fq���	�o���#��>�� ����yaz���<���$hZ公V9�r)�eM��M���mXB���(/�������|�h��ض��3����v�?d�*�d~������fv��Xf�X*�6Ζ��8��� }��-���Q3������'S,�g�u�Eo(�Z!��M�,���I�ui�c�~���T��Q����F�H������j��1s�W�jU�,+���*:ا���v��N��E��������p��Œ&Z���lǠ�+� t	Q9FU�3Ӛ�8�'ӆ1>U,�e��c���sJ�|P��>�G�\���(/+��(
v�R���.��ֆ�|�GgPdE.��
```

======================================================================
## 会话 026
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��             ��    ��~�3�l��IVI��e$��}��)����:cY�Npep$b��V�I��E�{)��m	�OI<\'�^ONXǟ�Wt4�L����vܛ��6�Ob���{���zm*��>����K��RI�><��X{^&v*S�$,�v��W�K
�&�J�[U4��֩�{�+`8� R�b��I�R�]�(:LWxc��gj��Sv��ҟY���K^Y�
���vy�#��x6��Wr�3F�e����'X�á$�$�$�]���j"iE���ȝV;���$FÍx��2l�(��-:�������SA
h[%^wsR�=�SD��)�C�'+��4��o\:N�͜�Ч�ɦ���8:��&�
�J �i*�hIJh�]$��T�j5"S�"�����c;��ó�*��}#�W�x�:/�8�����r��Y��8��R��FQ����fg	�_��cO]�KK,6�֯j��7���W枡�����!�2���gk9Z��(������6)�g�
pm�A��Q�?FH���S���z�@��y������=g5�C��Zy���n̜D��U�j��*�h ��K2�	:�l|4Os�����ڮ��_*g�R�DX����f�����v,��39�0�ǲMt�L��4��Ѐ_���ײ�Ҷ+���mt�P�u���E�]4��X��RN�g�$��3'm��=�&b��:4�:#,�:d8�����6�!��d�������杒%N{؂!5��!a$ln� +�����;��ݿ�b������\l��sReI>ng�~|��\��G�r��G���2�4�9q��F<p�eC��-��.���:�4�2��ѡ�9��t��R��q��䠚�`�)��&�J�k,�!�#��]8�mK�"�WE���M��佥2��1��G�o�cC�ϝX������^���4�h��N�����
uY��:|a/=->FȮ� ��#�����u�3f��2MJ�e�1N�JG�pBN��#9���l�R9��:L�b�e�
>�[ܚ,�5Gg��r���@�_���,�l���N34.W�;���2��,&���Z|��*�ԑ~�Br}�i�Wk��},j���&I�BR�I$Jg���y����EV:�UmW��ד�Ul�OK�UeU��u0:�N�h	���.Ly�դ��6�e�)l=�J.Ǝ�Kfw��8�l�J��]<�c��vT�*��<��0�~��(K�%(���8�F@��#6tMA5U�u����*/��vtc�]�D��q��e��&�t��P�A�Gs<���
a�;W矧+�:�%��-5F�������+6O`���},����;}�{>���D��>�\�z��pq�gN�L�M'ɯ6g^w�A2���-�֞泧��DF�6{�+t۔]��eAׇ��D��9��=25�?nH�:Oi�ٙ���5�5Є��������A�n� &��b��ƂW*��^�<�o�yhd�wrd�j�twx��⛳�I31�\$���)�we������*���sS���ܝ��Vg��#&����;�A���k��o�Kmmy�M�nck��Q1����:8m̀�v�c�j?Wa����=Wt�����?
"ƛ���t���|�z��wg�Ӧ3�ʝ82H<��687��Ο\�bl'!C��(�޻4՜,l����M��^vE�N��5�Ӵ���|��ms:��3�ϫ_l]>^�ܛ��Ӹ���q�t<�o���y�E�����󾗑�L���9gUO��������$N�V��:�QvMٝ��A*��t�9�t�>��#�f�8���DOn|c򺹼/���:�{���.wܝ�t��qv����i>�G~29-���8�+ne���=~�fF����㌆�J�g��L��o��z��,�{|��l*ss�D:9�S�T�?F�U�v�����F�^,�i�ZU�L��A�/�=?K˻C�'7WK�.�G��������>���g��3�s��C��4�˹ӎ���̅Z�O�������\��޲u�I��U���#I�V�����k��kIȪ�4�7R�<�썒�6N�{"�鱂�]*�U��)�YϞ2����d֮� ��>��[�nMP4��ruz���^�c&���̧k)N@r��=�r7^c�����Y�Ku�~*�С��;a������b���pcj�J����tB0�酪&[p�K�ڭή��K�A�*Z3h����(�IM*�t��Ԭ�My�Rn�7��N����7���8}N�.�I7�x�Ѵ(�_>��W�����9������;#u;8>�ɺs���n�����[��ѹ�r]My�������.e�=�~}�����v���ڮ�e��9�T��MUE��na8A�E;Jmbl�J�آ:>=��W"N]w�(�O��Xމ�Y��{t��[���['Vn<oO��2�@��ȿZ(ν�5+�8n���������t�	����_����1
```

======================================================================
## 会话 027
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/8e7381517f744784b19f97c29d7e350d20261213.jpeg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��           ��    ��i�jC�eGІ���C0�;8h����iC|Y9P5�Jbh\�*��-	�I4H�\�i
��T#eʊe�m6un�sH�������N�z�ߤ�:1��Q ��i�A���N�.8,�94�DΨS�fk�N�	��Ȣ�$�B��MR�|А4����-����q7�6`΁���4M@,�R9M�h��/�r	4sҭXs���%Q���2����t]G7�u�����Y#�9��7J��lD�M�����ɘ�N�@�.K��үY����V��%�"lK����w�����)������*�f&�xd�:Hd��BI~��g�¹ɯj�Z���e��&�z�x��K��c��t�y�����r����\x��sy�-jv�?c����ןs���xմ�VtUd�����V�\�.ίsC�a15���#'C1���٭���c�I"�)#���I,ӱςkV�˺��YXyj�b]����G��Y����tر�M��g��_K�� �v�� ���]wI�i�%����Ρ�2�G�j֓ݎ���?�R�o��fe��!�!�!�!$�I$d�$5��pT7s�@k�z�ct���]l�Ǯ�Ix��3��O���^��-^���\��hk��3˟M���:9{L(;l�qr���ӛ�j���K�W�[�~9Ź6o's������8^}\O��p�}���D$�LGb��	\�p�2M��g�!��A��.5����{r(�s�f�pF��@���������]����8��
�|�4Y����GS˪[X��ά���9�^k�t��ɻ�%�rG�z|K�wǡEJ���g;��?[Γ��	��N��Vvd6d;��I
Fb�γ��\�$�q��s=�X��÷NRvy����$���-�{�<ա�+�YK������:<^�Ջ����+�f~��I?LH��b&t��gI$'d������a�9&�d�)bx�s��OXS+�ٔ��BE�+1�}2�vԪ�"硵�u-��W��M�С�}�j�w�y��v��3��Iv棒1�!IRJT��'&������d���j�-�d���l9M��t�����Eٳ�>5��:�LP����\etSԱ�SE=Dٱ#�V�'���^��{���p�o'vk:FN�t��Ҳu+"uvI$��IXK=,k�1Gr�-a^�y7�麈��	
�kw��X��k�,E-���+Wp���v����"���_k��[7oF�8�9�Da��cz�Tm�yr��\�.�?�����|���x�z0�0�!�$74j4���bʝ2�k��>�cU��LқH��-M'LUCea�gO��^N�T�+s���>����WO=�Jr��D�7+j�p��-N�?g��r}�)��q�Ǉ�[�l�[�V�5�:˫jϧ7���nv��1�zq��ԩ��#�_[�M2��쐒C�q$ȒBI����t���-l�헣WW��̴���<�-���*9y��4r�%�� �J�-�,���zJ�?�]��)7�ۄ�ʝ�;y|}87�����/�&'cI�~�V�E����iMt�2�!i؅L��@�D
x�8�I#:�8�.I�OJ�Ǉ#�f:�16�5����H+�
��v�M�]9��g������i'��_�tX��G�����A���vtg^CR����-J�xgdzϛ�o6R%��@�� X�,L���D�X�������mՆ�T�����`ޫ�$`��o_K\��~��ơ���l����c7X��٣�y�F�y����~.[�qZ�u����U,M�mbK9v���pX���pA bE	��L,��ҊtH鴳�o=%+q9s!b7e�FK5�ջ�y!0���,�*^����{z9������`IN�Uˣ	�
$�� #e��wpFAc@"@���������m��^�|������V`$D�Oh�Vk����.yjg��6.���������U$��M�PZ��t���?��!N�N�#@"`Q0����t��������=�����^ ǿ��تJD�Q �q�8�կ<��cq�ƅ��&�-<rjKIYn�^�)��`���Y�cL��%�P�a$�I	������#`S�X��A��Y�6ay�B\͚4��� 0      ! "12@0#A$345B%&��  �<S�n,���Y3-�E�h�G�2�-�m�D̴Z-�E�vM��mM��pd�Fo#��A�4��	����.Aup�g��E�qnD�u>����ӆ�Ϫ+ytL��wrU�l<��U��d<��ݚ�+��Z�$�p�d@�����E�S|�M���O��d�w����j��r\iJ��{j���;������ &u��^1�� �R�Z�5L�5�;��u'���ٔ�˄�;
```

======================================================================
## 会话 028
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/2bc7031e0f0b4f939cf381e6340d75ea20261210.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��             ��             ��    �����A܆��3��i3�pfU0��q!�����T<"
"�3�X�",$<�`)�T<�B��N��U�Tl�U�EWҦ�?t�|bl���3��g�&Y���\��*Q9�VH��a�]ij>����� ���P0�^D�9�Oqu���X�5�����zqBW6��F{Z9^����E�!һ7���kR��+)u3��?|z��� D�Fқ�g?CJ��P�����xz]P�z
}h��A�T.��zճQz]��9e"5��SJޭ,�� �<�+�,�C�k8>�A`��v,��7���3:|��8�w�Y��㼽��eza=2�Xe6����w����O��v����3.0�Ĺ-�eT��^����ꑴ��.����f���w�ƊLMIL���g-�뎵V��e�
�k���P�K˟=rq;��ҩ??�smm�R�r�2��ʷ�Y�n�KA�\s�d�
v�l��**��*�17�mT?z�{��~�ū�����C�� p^~���j�;��E-[TͫirJxz>N�+	�)��:�ä�{k�:�U����ͱkTf����Z˱UH��[��ʕ(�b���#+��:V`h ̰�OJ�M�U=Az3J�^$����_@�̼^�#�]�;��LMO�K�@�AKV�f}3S��~���{����<����=��G�$#*�SK�!=m9�փ�iW���n��}�ۙ��cc�vD���|;E�d�	;�g6�fѢ�8o)��x���u���O'�����s���.bz�`��v��Lϼ��9�����g�pG���GΏ�KL�����(t�IJ�W�ll�z���%�V� ?�䠼��M�������vd�h�Y`T���ߦ�?�����H(�	�����D�>gШ�s��Ha��U�;��^���L �R�o13Sj��;S��F~]�s��FҭGK��ȓ}>&����%&0(��������izh���2��� �U�_#7�i�F>HZ�^�Ԅ&�Bsh=~j�K��t�y����R�������뙫�zX�g/��+����*^�j�[MM�����0�97i�j�S�M�g-�"{~s(�'U'[%ņO��Z�����=ѝ���zv�w$Վ�1�Nʨ-4ګ��OO�j�pY#kMdD�Y͟�k�����k0���]"?��� 3��td�e�� *Ot�m����g^�ٻ�����M8 ��!����yN�u�C��Z�:�wqvJ�IGj�=�H�LL]U��J^70�
�	H.&U������f�S̳K�����Y�n֥�?�}���C����rT��\�E��Fj�:�����|�d4!�]\�r����K�Z3���"�}�pv����Uq+刴8��ʱ�8pL59ZYW�	��7�Q��q�Oz�[�F��� ��Z��vZ���~|.��\���4}�o�߀�/OꞤ���f��<k�k#��>��o,��3���F�7秊�� ��v�f�^UW���!���(�D�t�/��c�ƙ�_D�'e��mjQgZ�xE
2o���T+�mk{3����o/��»�|y�k��^���{N���r才���n4uO���#di��e�q��>R��Uz� B���H1ӛ|����n"F0���U�N�*�[�r��
: �Dj�i��1j�X��x�,��GV�:2�]�ڏO��N���}E�A[,&֓�Uv�0Ӥu���k5���sMcB�ƙ� D⺭�ϋ�9�C�q�-�;�z�/;?���� K~w���U�8��z�h��3���@�Q�(�X�KWԺvk9�����hf ���qK8x�"������#�Wn�(�,�K�A�]�$��´t)�9�_�GY��� �0��A�������i�w��d�y�F�:�s�T��t5��P�	�JxH����|�����D1�b!`�e�JN��l�(Q�f�M=!�Cۙ.A�=�ֵu�Tp�e��>�����9�W�__�+��D�\=��C�ۭ�o\�仮fk/["�H'֙��e��}@��G�A̻��@I	�&�!�&_	v�N��f���r��
/4���)��=~���:�]pL��7��㳮_�\�<ִ��V��ˎ���G��#����o��\�m�u)}��{v���i�t�qv�`�Vc[g�ǻ���L�mW��3G�3z��O�������p����[�:tf���f=\i�Yudb�����V�|r�Ze���W9-��	�k�:�(���z)w������:*kA����*�RiTa���O6����y2�\���6�3�qo�u���a覻*m�/�J���Me��blv���F��жp�񫋹W��CEr��8�oK�U�N�O��w�Fyеa��e�t�wh��	hzL�����>'��,D�N�b���{/S�l�1
�Gʧ� :g���A��u��W>�����&i�2ß!~��̵���Y�u,�C��3�������?�f}@!�F>�Υ�L��7~|�۾�7�ӟlɟV���g94P�3z��)ifet����8�e�@�k�ع�<ܼ!i To��5�ǉ5���T�F���:�Z�8ן��3����3*+�M��8����zXQ��<0�V�>Z��=��������oE���澯o��r�5�d�Ԝ�p�k�L��B���S�X�T/O�쩴V�F"�{"�K��ԥ�ʙ�fs}w3_��RL����&��깊�2���nbN������K�?4� %:�M��V�p;VfMpP��� G�<\�n;�`�J�ϭ��N_[q��.�;�Ń���9$���e55�|�J0�&���;�t
�����kU�țĞ�>l�i�{�����#s��0��s�mw����n�*� ]�_ө�E,�͘FiJ%E{!Qhљ��)��,���q� ��{@���6�C����61�ʶ��0/V
```

======================================================================
## 会话 029
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/fb15f0cb902b4d929187704372cbbc6b20261210.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��               ��             ��    Ȥ�T��QB�F�K�8��JX�.���gR8��s�8������C� I I I �R�u I �QP�Ȯ��U\����4�uu5ծ|���Eca���{��H����6���Oe�̺c���$�$�$�$�$�$���8���������ΠK��C�h�s�^��KLz �C�[<�\�R$�j]�9o��/*������`:p�D�)d��k*�ц7��3-�}�W��^2y�jF!��Z�3{J���S�[��ˤ�������.��H���W���1��o�Z�f��P>�V�{rI4�A�uk
��#V>|�-��J��"��H�&�0��������]�:34�d:��:�Dه�}[ӻedV�D��=�:Υָ������.�-�U��c8��Za��ݵIV�:�T>w��SVtD�R�12U4W{[�7sЎ�Oͮat]�'�*J'4S��!����p��$Q�IؐM8}A���e�(NH��\5�<&P��+J�,P�S(PMȸ(z�yStsώ�(�Ĝb�>���)�J5"�!$M�"����З�^t�&C�]S�z<6|��k�
6�7��Վ���5�.�\���Fb�Y���+#N'cn���J���c&|�17t���ڻ�I*�"�3�ޥV�fr�_�b;!��׺#|���[d3��?�ĭZ>u~�-��ٓO�칉='4�+��"���UXFo��2��@�i��fr�|�T�.�q���YkZ�+:ǵ�nnx��297���r3;�Sf�[]͞|��2-����ZK�&9��KN˭�'Е�Qj��y�����Yk?�Y�#����;�����=%��59{��֔cSn����*"acg���^�����h��.�3)Zϟ����K��͡���l�A�;I����f,Z��Ǣ�Z%A2F\E�f�ԑa]R������(�p�.������-k��'&碖E�%(��Mt�ȩ����k�p��{L�L>W�1ɍ��ib��{)>��f��a���{�l��B��"�����VWw�8M"-�F�j�Ë�M[e��+��5kOs)cr�f#jrҞ"`�2̩�]�r�]�b��&�������5�iy�򏉃*-%�D�x�T�F�Ӛ�q�z��"ĹC֯r����L�Wv�?I�}Vw��M�99#4�{�3+�m��w.m�Bs���ͲZWM=�";����v��iS���5�3@�TT�)�$\�V�"�_0���&3�l�KK�R%���щ)9���B�k��Z�\kV�!����ыwm�w[W�	��J�;��kU�� ³g٬��\���\��;u��x��C<���Y����u�o����x�Zgb ��D�c:.\Ɏ�#y�\���B�dQ��NR��A9���������t3GK�2�<��S�ь~��l��F����QӬ�QD!w1j�C#`���1���E�g���!	�h�fǹ^ž"�|7w��鎚�v&�I���A�i��5�'��>X��(_ƶ[z�%Q��.(��H��WS^��%�VT��r�������H��m�<�M��V�ةu�>*B1�P"���3H�:=�N.",�h:� A^��#�r�*�����dɲ�Ik�C�|�wO.�V���I�	�n6?V�'K��7H�%*�A�Dc,�sI�;D%��*=5D��Y���2��y��枘*a�|�L���\��馔y��//q�F��e�T֢EN��*�l���u�̐ʠ�g�;|k&P礧���T������ef����h�f�Ժ><��9qM`�5�-&�Β�f�����yl� 3����x�r���'����buL���h9&�NU��KH��������ҭ>�����d�I0�iu��P��+1��=+P���S��	�����OR���8�k���1$�.tp��vF�>.�ln��BJ"{�72A3"��r��U#��r��\�69���K�	zM@��Lxw��uq���	1��I8�u��!�Ĝ��U5�.t:޴+&� tM�&H+N.�gz�@K%,Ni�7�c�9#VJ�Oc�Φx�gz�t����r��$oԉp��cq3G�<KI�WC���Sؤ�&�:�c� {�h��nK�iW�G( ]��	I1S���I�8�
��w���y�NR}r� Q�,9�<��a�{E ^4������K�8� ڌ�[du�V�d�$ӒU*78� �	�|�@ު������킧���$dMKf�f��ύ)�4-3���8���6�ʙ[d��{P>.������PI�VdMm9-
.��"`��m�SDH���`e����&�p��T���]z�T�p7RX�-?�q�2eG��I����<60����OgEX�V7c��K��?�"Eo�h�����U��s;9xN�g4q:h�I��Δ>�7�2h7�\]�_I�nd���t�*B���V:\E�]�5S���Ͱ�e��oz1�z���е^EĊ�n�V���d�S����<����k2&j­��V���y���'$���B���\���� ���\����2���!5�>��7-��}en�tǟS��e��5rb��s�:ʛ�����+:�&�[�YOK���vy������AݾDs�p�揽���i�ׯJ\z�#�ۈF[�� P�{OH~}]mV����X\��K3o�]n�9������op��n?T3��VAKmU��^�<��f�YΘ�߱W��vtq��	Q��Yp#y='��ף�����f��v�m�ܚ���:��2��<.�[Â��i����Iq���q@6n�W$���zi��s�U&ZV��7��hu#�b]&�-�h����tM4n^��y�g�8uS�GI�V��9�r^�s�t���+��5GYm�����'m�re�|�t��=wOM�}ߙ����K�3���g�N�M;
```

======================================================================
## 会话 040
**请求**:
```
POST https://api.kurobbs.com/user/notice/enterTab HTTP/1.1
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
Content-Length: 6
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

type=3
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "7e3b8587-93fa-41e4-bb91-0e2d014df6aa"
}
```

======================================================================
## 会话 041
**请求**:
```
POST https://api.kurobbs.com/forum/dynamic/isRedPoint HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": 0,
  "msg": "请求成功",
  "success": true,
  "traceId": "4baf0552-6c25-45ef-9394-7fd3e258d42e"
}
```

======================================================================
## 会话 042
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "3ae0fc4b-1b13-4467-976a-df27a596f151"
}
```

======================================================================
## 会话 043
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 044
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394437964",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "88facb40-5657-4d82-a610-834881da2ebe"
}
```

======================================================================
## 会话 045
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 0,
      "gender": 3,
      "goldNum": 3360,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 12:11:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5a1000a2-ea03-4753-87a3-7090ae097997"
}
```

======================================================================
## 会话 046
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 5D B4 B3 CF AB C7 F4 7B 84 24 94 BC 2C 52 31 DC 80 F6 19 DE FC 36 C7 18 B5 92 A5 E3 6B 31 0D E1
"Time": 2080/6/4 1:20:29
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 047
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "7a503f39-022e-4444-a578-5d53fc3ddd7a"
}
```

======================================================================
## 会话 048
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394438145",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "8042667e-4aec-4338-862d-1a42f962a79a"
}
```

======================================================================
## 会话 049
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "64d3f8bb-08b5-47d5-a3b3-db2b38a358d8"
}
```

======================================================================
## 会话 050
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394465860",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "195d0e8b-8b4e-47c9-b931-ec4302249aac"
}
```

======================================================================
## 会话 051
**请求**:
```
POST https://api.kurobbs.com/aki/widget/refresh HTTP/1.1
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
Content-Length: 17
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

type=1&sizeType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": {
    "gameId": 3,
    "userId": 25**43,
    "serverTime": 1797394466,
    "serverId": "76402e5b20be2c39f095a152090afddc",
    "serverName": "鸣潮",
    "signInUrl": null,
    "signInTxt": "已完成签到",
    "hasSignIn": true,
    "roleId": "10**28",
    "roleName": "星**子",
    "energyData": {
      "name": "结晶波片",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/energy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 126,
      "total": 240,
      "refreshTimeStamp": 1797435365,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "livenessData": {
      "name": "活跃度",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/liveness.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 100,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "battlePassData": [
      {
        "name": "电台等级",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1,
        "total": 0,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      },
      {
        "name": "本周经验",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1700,
        "total": 12000,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      }
    ],
    "storeEnergyData": {
      "name": "结晶单质",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/storeEnergy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 480,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "towerData": {
      "name": "逆境深塔·稳定区",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/tower.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 12,
      "refreshTimeStamp": 1799006400,
      "timePreDesc": "深境区",
      "expireTimeStamp": 0
    },
    "slashTowerData": {
      "name": "冥歌海墟",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/slashTower.png",
      "key": null,
      "value": "未解锁",
      "status": 1,
      "cur": 0,
      "total": 0,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyData": {
      "name": "战歌重奏",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 3,
      "total": 3,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyRougeData": {
      "name": "千道门扉的异想",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 6000,
      "refreshTimeStamp
```

======================================================================
## 会话 052
**请求**:
```
CONNECT web-static.kurobbs.com:443 HTTP/1.1
Host: web-static.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: D4 DB 57 D8 81 18 96 BC 66 D3 9C 27 55 1E 00 8D DE 96 FB 10 50 88 F7 A3 51 8F BF F6 FA EB F0 F3
"Time": 2085/1/7 0:22:44
SessionID: 99 75 68 83 89 F5 0D A9 3F A4 9A 3D B9 0A 55 91 66 FD CC E5 2F 49 FD BE 9E 20 C7 E9 28 3A F4 14
Extensions: 
	grease (0x6a6a)	empty
	server_name	web-static.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0xdada], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 DA DA 00 01 00 00 1D 00 20 55 EB D9 2F 97 03 4E 18 4B 5F 07 BD 28 BB 01 F6 EA 8F 61 
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 053
**请求**:
```
GET https://web-static.kurobbs.com/mcbox/index.html HTTP/1.1
Host: web-static.kurobbs.com
Connection: keep-alive
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: none
Sec-Fetch-Mode: navigate
Sec-Fetch-User: ?1
Sec-Fetch-Dest: document
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
If-None-Match: W/"D668819204410B39398D9498FA62622B"
If-Modified-Since: Wed, 14 Oct 2026 10:05:08 GMT
```
**响应** `HTTP/1.1 304 Not Modified`:
```json

```

======================================================================
## 会话 054
**请求**:
```
CONNECT event.kurobbs.com:443 HTTP/1.1
Host: event.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 94 3B 3F 1C C0 FB 47 A9 BC C1 AA 9E AE 9A 03 44 A0 62 89 F4 68 3B A1 6A D6 65 2F 34 2E 6D FC D2
"Time": 1985/1/7 8:34:28
SessionID: 82 2B 5D 49 3D 17 8C 0A D3 CA FE F4 58 61 15 3A 71 49 B2 C8 7E A4 07 35 2C A4 80 12 D7 86 D8 38
Extensions: 
	grease (0xcaca)	empty
	server_name	event.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0xdada], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 DA DA 00 01 00 00 1D 00 20 17 30 87 47 9E 48 5B 56 2F 3F 40 EA 2B 1E BF 5B EC 46 A8 11 B0
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 057
**请求**:
```
GET https://event.kurobbs.com/event/ip HTTP/1.1
Host: event.kurobbs.com
Connection: keep-alive
Accept: application/json, text/plain, */*
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
218.194.37.209
```

======================================================================
## 会话 062
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 16 89 60 36 53 AF C3 D1 BC 55 B9 13 E6 FB 16 A3 6E AA 3E 18 30 F8 AC AE CD F6 30 03 C7 4D BC 42
"Time": 1998/11/29 7:36:54
SessionID: 42 85 54 AD 76 4A 0C 0C C9 E3 C9 FB FA E1 E8 D0 6E 25 CA 88 EB FF 9C C3 FB 32 22 F2 E5 8A E9 B0
Extensions: 
	grease (0x7a7a)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0x9a9a], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 9A 9A 00 01 00 00 1D 00 20 72 A0 5E 3F 6B A5 51 04 7C 4D 61 93 45 C7 11 D5 F9 9F 64 27 61
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 064
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/requestToken HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 066
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/requestToken HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
source: android
b-at: 
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"accessToken\":\"f2a57c744de843ed9f58879a93c57678\",\"tokenRequire\":false}",
  "success": true
}
```

======================================================================
## 会话 067
**请求**:
```
POST https://web-sentry.kurogame.com/api/12/envelope/?sentry_key=bc72eb29f0e4405da5a335813bd224f2&sentry_version=7&sentry_client=sentry.javascript.vue%2F7.87.0 HTTP/1.1
Host: web-sentry.kurogame.com
Connection: keep-alive
Content-Length: 514
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: text/plain;charset=UTF-8
Accept: */*
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Referer: https://web-static.kurobbs.com/
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

{"sent_at":"2026-12-16T04:14:26.482Z","sdk":{"name":"sentry.javascript.vue","version":"7.87.0"}}
{"type":"session"}
{"sid":"166f3f9ef8a1462a8d433fed85a2849d","init":true,"started":"2026-12-16T04:14:26.482Z","timestamp":"2026-12-16T04:14:26.482Z","status":"ok","errors":0,"attrs":{"release":"0.0.3","environment":"production","user_agent":"Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0"}}
```
**响应** `HTTP/1.1 200 OK`:
```json
{}
```

======================================================================
## 会话 070
**请求**:
```
OPTIONS https://api.kurobbs.com/user/role/queryUserId HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 071
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: E5 E2 BC 00 50 93 0B A5 74 BB D2 A7 25 E9 2B 1F 5E BF B4 5E D6 2D E4 73 23 7B 41 27 1B 40 FC 1D
"Time": 1970/5/24 14:34:13
SessionID: 71 59 78 D0 3C E2 9C A8 F9 EC A4 5A 83 FF FD 7B 9D 46 5D 5A 28 B3 0C BB 5B 17 24 17 D7 6B 1F AD
Extensions: 
	grease (0xdada)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0x7a7a], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 7A 7A 00 01 00 00 1D 00 20 D7 B4 79 14 8D 62 F7 FF 5E 9B C2 A2 3B AB C8 E4 4C 3A 5C 3B 04
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 073
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 5C 2E FF A4 86 D2 67 EF 9B 74 A7 96 F4 CF A0 78 32 E4 A6 E1 D5 55 CC EB 12 07 24 14 BF 03 3E DD
"Time": 2057/9/20 12:49:32
SessionID: 14 AF 64 B3 C8 9C 52 02 EA DD 52 89 6A 97 C1 B7 3C 35 C0 FE B1 80 A6 D0 1B 33 72 5C CA D9 C8 AC
Extensions: 
	grease (0x5a5a)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0xaaaa], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 AA AA 00 01 00 00 1D 00 20 CF 51 57 10 18 85 42 58 3E 4A 52 6E 56 BC 90 CF 0D C2 90 5E 6C
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 074
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/getShowSettings HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 075
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: F0 67 E2 E8 D8 F3 66 16 8A 61 4A B2 61 32 07 A5 ED D0 E2 EC A2 1F C6 36 DF DB 67 18 42 9E 98 66
"Time": 2093/10/23 23:57:36
SessionID: 83 5E ED CA D3 8A 1A A5 48 85 A8 FD 0B A8 3D 50 9E BE 45 83 96 C5 86 18 CB 69 D2 0E 40 06 5D A7
Extensions: 
	grease (0x4a4a)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0xdada], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 DA DA 00 01 00 00 1D 00 20 88 1B B5 15 02 5D B4 58 C2 32 49 92 86 5A 76 7F AF 62 88 90 8
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 077
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/blockConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: GET
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 078
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: A9 6D 3E 07 5E 5C 0E 6D 69 2A E3 26 B4 12 93 24 97 97 65 F0 EF 0C C2 77 A2 9B 81 F0 E6 F2 24 04
"Time": 1973/11/7 22:50:17
SessionID: 2F A8 3D 87 87 72 BE BD 9C 81 AF E2 8F 7B 18 A8 58 B0 B5 A2 F5 6E B6 90 E0 CB D0 50 49 F5 19 BA
Extensions: 
	grease (0xdada)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0x1a1a], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 1A 1A 00 01 00 00 1D 00 20 47 C8 EB 6D 26 45 D6 50 B0 18 E9 57 70 D2 05 56 0A A9 21 EB 69
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 079
**请求**:
```
POST https://api.kurobbs.com/user/role/queryUserId HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": "25715743",
  "msg": "请求成功",
  "success": true,
  "traceId": "03abf8d8-a226-454a-982e-ea9e23584cf3"
}
```

======================================================================
## 会话 080
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/getShowSettings HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "[{\"code\":0,\"name\":\"我的资料\",\"open\":true},{\"code\":1,\"name\":\"探索数据\",\"open\":true},{\"code\":2,\"name\":\"挑战数据\",\"open\":true},{\"code\":3,\"name\":\"角色数据\",\"open\":true},{\"code\":4,\"name\":\"投影图鉴\",\"open\":false},{\"code\":5,\"name\":\"我的称号\",\"open\":true},{\"code\":6,\"name\":\"我的数据坞\",\"open\":true},{\"code\":7,\"name\":\"科考摩托\",\"open\":true}]",
  "success": true
}
```

======================================================================
## 会话 081
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: keep-alive
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 62 18 44 D5 6F 79 51 0D 49 2D A7 95 DC E4 2D E3 6B 81 9A 84 64 ED 47 FC FF 2E 95 DB F3 6C 3F 44
"Time": 2083/5/20 11:34:58
SessionID: 0E 0A EF 4B D6 72 81 92 DB 40 01 57 20 ED 3E 8F 1E 98 B5 0B 71 28 3D 0C B4 6B 06 48 7F 3D E7 E4
Extensions: 
	grease (0xfafa)	empty
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	grease [0xfafa], x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	SessionTicket	empty
	ALPN		h2, http/1.1
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512
	SignedCertTimestamp (RFC6962)	empty
	key_share	00 29 FA FA 00 01 00 00 1D 00 20 74 F0 97 DA 13 6C AF 7B 5B 95 F1 39 F0 57 B9 66 89 65 81 7B 23
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 082
**请求**:
```
GET https://api.kurobbs.com/aki/roleBox/akiBox/blockConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "[{\"blockHeight\":69,\"blockIcon\":\"https://web-static.kurobbs.com/adminConfig/119/block_icon/1745476106671.png\",\"blockId\":1,\"blockName\":\"咕咕\",\"blockPath\":\"(34,-13.5) ,(38,-2.5) ,(38,10.5) ,(34,20.5) ,(25,29.5) ,(11,34.5) ,(-6,34.5) ,(-18,31.5) ,(-36,33.5) ,(-39,31.5) ,(-39,27.5) ,(-37,25.5) ,(-40,18.5) ,(-39,12.5) ,(-34,5.5) ,(-31,5.5) ,(-29,7.5) ,(-28,-0.5) ,(-35,-6.5) ,(-36,-10.5) ,(-25,-26.5) ,(-21,-28.5) ,(-9,-29.5) ,(-6,-31.5) ,(-2,-31.5) ,(0,-33.5) ,(4,-33.5) ,(7,-28.5) ,(26,-20.5)\",\"blockSort\":1,\"blockWidth\":78},{\"blockHeight\":72,\"blockIcon\":\"https://web-static.kurobbs.com/adminConfig/119/block_icon/1745476104243.png\",\"blockId\":2,\"blockName\":\"叮咚咚\",\"blockPath\":\"(-23.025, 36) , (-24.025, 34) , (-29.025, 32) , (-30.025, 21) , (-33.025, 18) , (-35.025, 12) , (-34.025, 3) , (-32.025, 0) , (-38.025, -18) , (-38.025, -25) , (-31.025, -30) , (-13.024999999999999, -36) , (-0.02499999999999858, -36) , (1.9750000000000014, -33) , (25.975, -36) , (31.975, -31) , (31.975, -21) , (33.975, -13) , (32.975, -6) , (36.975, 2) , (35.975, 26) , (29.975, 33) , (-6.024999999999999, 36)\",\"blockSort\":2,\"blockWidth\":75},{\"blockHeight\":68,\"blockIcon\":\"https://web-static.kurobbs.com/adminConfig/119/block_icon/1745475755788.png\",\"blockId\":3,\"blockName\":\"阿布\",\"blockPath\":\"(-8, 34) , (-17, 29) , (-28, 32) , (-34, 30) , (-43, 30) , (-46, 27) , (-47, 21) , (-51, 18) , (-52, 11) , (-49, 5) , (-41, 4) , (-35, 1) , (-19, -15) , (-12, -18) , (-11, -24) , (-7, -26) , (-6, -30) , (-2, -33) , (4, -33) , (9, -31) , (14, -26) , (16, -18) , (26, -13) , (38, 3) , (40, 3) , (42, 6) , (48, 6) , (53, 10) , (53, 18) , (50, 22) , (45, 23) , (45, 27) , (43, 30) , (33, 30) , (31, 32) , (23, 32) , (20, 34)\",\"blockSort\":3,\"blockWidth\":106}]",
  "success": true
}
```

======================================================================
## 会话 084
**请求**:
```
OPTIONS https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 088
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/refreshData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 091
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 20
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5d21acf9-8295-4642-9e4c-e7c126673588"
}
```

======================================================================
## 会话 093
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/refreshData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": true,
  "success": true
}
```

======================================================================
## 会话 102
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/baseData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 103
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/titleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 104
**请求**:
```
OPTIONS https://api.kurobbs.com/user/role/findRoleList HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 105
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/roleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 107
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/modelConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: GET
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 108
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/widget/getData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source,token
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 110
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/challengeIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 111
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/exploreIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 112
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/slashIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 113
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/calabashData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 114
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/towerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 115
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/moreActivity HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 117
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/motor HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 118
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/navigationConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: GET
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 119
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/nameCard HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 120
**请求**:
```
OPTIONS https://api.kurobbs.com/aki/roleBox/akiBox/newTowerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Accept: */*
Access-Control-Request-Method: POST
Access-Control-Request-Headers: b-at,devcode,did,source
Origin: https://web-static.kurobbs.com
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Sec-Fetch-Mode: cors
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json

```

======================================================================
## 会话 121
**请求**:
```
POST https://api.kurobbs.com/user/role/findRoleList HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43&gameId=3
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "achievementCount": 41,
      "actionRecoverSwitch": false,
      "activeDay": 19,
      "fashionCollectionPercent": 0,
      "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
      "gameId": 3,
      "gameLevel": "28",
      "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
      "id": "4770176",
      "isDefault": true,
      "phantomPercent": 0.041,
      "roleId": "10**28",
      "roleName": "星**子",
      "roleNum": 9,
      "serverId": "76402e5b20be2c39f095a152090afddc",
      "serverName": "鸣潮",
      "userId": "25**43",
      "widgetHasPull": false
    }
  ],
  "msg": "请求成功",
  "success": true,
  "traceId": "15756485-b3c9-489f-9efa-067283abfa2b"
}
```

======================================================================
## 会话 122
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/roleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"roleList\":[{\"acronym\":\"pbz\",\"attributeId\":5,\"attributeName\":\"衍射\",\"breach\":2,\"chainUnlockNum\":2,\"isMainRole\":true,\"level\":50,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716030969079.png\",\"roleId\":1501,\"roleName\":\"漂泊者\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623673352.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623225565.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1501,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782861290.png\",\"skinId\":81001501,\"skinName\":\"远方旅人\"},\"starLevel\":5,\"totalSkillLevel\":7,\"weaponTypeId\":2,\"weaponTypeName\":\"迅刀\"},{\"acronym\":\"yy\",\"attributeId\":4,\"attributeName\":\"气动\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":40,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716031170021.png\",\"roleId\":1402,\"roleName\":\"秧秧\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623565256.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623687694.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1402,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782547418.png\",\"skinId\":81001402,\"skinName\":\"裁羽行歌\"},\"starLevel\":4,\"totalSkillLevel\":7,\"weaponTypeId\":2,\"weaponTypeName\":\"迅刀\"},{\"acronym\":\"cx\",\"attributeId\":2,\"attributeName\":\"热熔\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":20,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716031234646.png\",\"roleId\":1202,\"roleName\":\"炽霞\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766622958591.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623200018.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1202,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782525347.png\",\"skinId\":81001202,\"skinName\":\"时刻准备\"},\"starLevel\":4,\"totalSkillLevel\":7,\"weaponTypeId\":3,\"weaponTypeName\":\"佩枪\"},{\"acronym\":\"bz\",\"attributeId\":1,\"attributeName\":\"冷凝\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":40,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716030474112.png\",\"roleId\":1103,\"roleName\":\"白芷\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623041487.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623922819.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1103,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782578315.png\",\"skinId\"
```

======================================================================
## 会话 123
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/baseData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"achievementCount\":41,\"achievementStar\":49,\"activeDays\":19,\"bigCount\":13,\"boxList\":[{\"boxName\":\"朴素奇藏箱\",\"id\":1,\"num\":18},{\"boxName\":\"基准奇藏箱\",\"id\":2,\"num\":14},{\"boxName\":\"精密奇藏箱\",\"id\":3,\"num\":6},{\"boxName\":\"辉光奇藏箱\",\"id\":4,\"num\":1}],\"chapterId\":29,\"creatTime\":1716449322510,\"energy\":126,\"id\":106714828,\"level\":28,\"liveness\":0,\"livenessMaxCount\":100,\"livenessUnlock\":true,\"maxEnergy\":240,\"name\":\"星星的孩子\",\"phantomBoxList\":[{\"id\":1,\"name\":\"潮汐之遗·绿\",\"num\":8},{\"id\":2,\"name\":\"潮汐之遗·紫\",\"num\":2},{\"id\":3,\"name\":\"潮汐之遗·金\",\"num\":1}],\"roleNum\":9,\"rougeIconUrl\":\"xxxxx\",\"rougeScore\":0,\"rougeScoreLimit\":6000,\"rougeTitle\":\"千道门扉的异想\",\"serverTime\":1797394468,\"showBirthIcon\":false,\"showToGuest\":true,\"smallCount\":26,\"storeEnergy\":0,\"storeEnergyIconUrl\":\"https://web-static.kurobbs.com/gamerdata/widget/game3/storeEnergy.png\",\"storeEnergyLimit\":480,\"storeEnergyRecoverTime\":0,\"storeEnergyTitle\":\"结晶单质\",\"treasureBoxList\":[{\"id\":1,\"name\":\"朴素奇藏箱\",\"num\":8},{\"id\":2,\"name\":\"基准奇藏箱\",\"num\":13},{\"id\":3,\"name\":\"精密奇藏箱\",\"num\":6},{\"id\":4,\"name\":\"辉光奇藏箱\",\"num\":1}],\"weeklyInstCount\":3,\"weeklyInstCountLimit\":3,\"weeklyInstIconUrl\":\"https://web-static.kurobbs.com/gamerdata/widget/game3/weeklyInst.png\",\"weeklyInstTitle\":\"战歌重奏收取次数\",\"worldLevel\":3}",
  "success": true
}
```

======================================================================
## 会话 124
**请求**:
```
GET https://api.kurobbs.com/aki/roleBox/akiBox/modelConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"configList\":[{\"enable\":true,\"modelId\":10901,\"modelName\":\"日常数据\",\"priority\":8},{\"enable\":true,\"modelId\":10902,\"modelName\":\"我的资料\",\"priority\":7},{\"enable\":true,\"modelId\":10903,\"modelName\":\"共鸣者\",\"priority\":6},{\"enable\":true,\"modelId\":10904,\"modelName\":\"挑战数据\",\"priority\":5},{\"enable\":true,\"modelId\":10905,\"modelName\":\"探索数据\",\"priority\":3},{\"enable\":true,\"modelId\":10906,\"modelName\":\"数据坞\",\"priority\":2},{\"enable\":true,\"modelId\":10907,\"modelName\":\"工具导航栏\",\"priority\":1},{\"enable\":true,\"modelId\":10908,\"modelName\":\"科考摩托\",\"priority\":4}]}",
  "success": true
}
```

======================================================================
## 会话 125
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/titleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"showToGuest\":true}",
  "success": true
}
```

======================================================================
## 会话 126
**请求**:
```
POST https://api.kurobbs.com/aki/widget/getData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 85
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

type=2&sizeType=1&gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": {
    "gameId": 3,
    "userId": 25**43,
    "serverTime": 1797394467,
    "serverId": "76402e5b20be2c39f095a152090afddc",
    "serverName": "鸣潮",
    "signInUrl": null,
    "signInTxt": "已完成签到",
    "hasSignIn": true,
    "roleId": "10**28",
    "roleName": "星**子",
    "energyData": {
      "name": "结晶波片",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/energy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 126,
      "total": 240,
      "refreshTimeStamp": 1797435365,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "livenessData": {
      "name": "活跃度",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/liveness.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 100,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "battlePassData": [
      {
        "name": "电台等级",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1,
        "total": 0,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      },
      {
        "name": "本周经验",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1700,
        "total": 12000,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      }
    ],
    "storeEnergyData": {
      "name": "结晶单质",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/storeEnergy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 480,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "towerData": {
      "name": "逆境深塔·稳定区",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/tower.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 12,
      "refreshTimeStamp": 1799006400,
      "timePreDesc": "深境区",
      "expireTimeStamp": 0
    },
    "slashTowerData": {
      "name": "冥歌海墟",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/slashTower.png",
      "key": null,
      "value": "未解锁",
      "status": 1,
      "cur": 0,
      "total": 0,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyData": {
      "name": "战歌重奏",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 3,
      "total": 3,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyRougeData": {
      "name": "千道门扉的异想",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 6000,
      "refreshTimeStamp
```

======================================================================
## 会话 127
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/exploreIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"detectionInfoList\":[{\"acronym\":\"azz\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030815569.png\",\"detectionId\":310000090,\"detectionName\":\"阿嗞嗞\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"spzs\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031095744.png\",\"detectionId\":310000070,\"detectionName\":\"审判战士\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"jyds\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031161397.png\",\"detectionId\":320000010,\"detectionName\":\"坚岩斗士\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"kcc\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031321014.png\",\"detectionId\":310000080,\"detectionName\":\"咔嚓嚓\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"hxx\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030979166.png\",\"detectionId\":310000100,\"detectionName\":\"呼咻咻\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"hslq\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031247513.png\",\"detectionId\":310000270,\"detectionName\":\"寒霜陆龟\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"cmg\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031258622.png\",\"detectionId\":320000090,\"detectionName\":\"刺玫菇\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"cmg\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030989042.png\",\"detectionId\":310000220,\"detectionName\":\"刺玫菇（稚形）\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"jzls\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031491490.png\",\"detectionId\":310000030,\"detectionName\":\"惊蛰猎手\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"zdls\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031120625.png\",\"detectionId\":320000050,\"detectionName\":\"振铎乐师\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"zyls\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030876719.png\",\"detectionId\":320000040,\"detectionName\":\"奏谕乐师\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"zzt\",\"boxSort\":110,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1719545197465.png\",\"detectionId\":310000360,\"detectionName\":\"侏侏鸵\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"pssw\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031161358.png\",\"detectionId\":320000060,\"detectionName\":\"磐石守卫\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\
```

======================================================================
## 会话 130
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/challengeIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"challengeList\":[{\"country\":{\"bgColor\":\"\",\"countryId\":100004,\"countryName\":\"演武\",\"detailPageAreaMaskColor\":\"\",\"detailPageAreaPic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_area_pic/\",\"detailPageDarkColor\":\"\",\"detailPageFontColor\":\"\",\"detailPageImage\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_icon/\",\"detailPageLightColor\":\"\",\"detailPagePic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_pic/\",\"detailPageProgressColor\":\"\",\"homePageIcon\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon/\",\"homePageImage\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon_two/1783652611738.png\"},\"indexList\":[{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1794443966766.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1794443749711.png\",\"bossId\":33010,\"bossLevel\":60,\"bossName\":\"天傀劫煞\",\"contryId\":100004,\"difficulty\":0,\"sort\":111},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1787185812719.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1787186496290.png\",\"bossId\":32010,\"bossLevel\":60,\"bossName\":\"万囮牢·朽躯\",\"contryId\":100004,\"difficulty\":0,\"sort\":110},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1783652817774.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1783652660456.png\",\"bossId\":31010,\"bossLevel\":60,\"bossName\":\"达妮娅\",\"contryId\":100004,\"difficulty\":0,\"sort\":109}],\"sort\":130},{\"country\":{\"bgColor\":\"\",\"countryId\":100001,\"countryName\":\"同步\",\"detailPageAreaMaskColor\":\"\",\"detailPageAreaPic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_area_pic/\",\"detailPageDarkColor\":\"\",\"detailPageFontColor\":\"\",\"detailPageImage\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_icon/\",\"detailPageLightColor\":\"\",\"detailPagePic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_pic/\",\"detailPageProgressColor\":\"\",\"homePageIcon\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon/\",\"homePageImage\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon_two/1766629979436.png\"},\"indexList\":[{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1780554054284.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1780554650025.png\",\"bossId\":30010,\"bossLevel\":60,\"bossName\":\"无铭探索者\",\"contryId\":100001,\"difficulty\":0,\"sort\":108},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1780554727957.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1780554045190.png\",\"bossId\":29010,\"bossLevel\":60,\"bossName\":\"辛吉勒姆\",\"contryId\":100001,\"difficulty\":0,\"sort\":107},{\"bossHeadIcon\":\"https://web-static
```

======================================================================
## 会话 133
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/slashIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":false}",
  "success": true
}
```

======================================================================
## 会话 134
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/calabashData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"baseCatch\":\"15%\",\"catchQuality\":3,\"cost\":10,\"curExp\":90,\"isUnlock\":true,\"level\":5,\"maxCount\":748,\"phantomList\":[{\"maxStar\":4,\"phantom\":{\"acronym\":\"jyds\",\"boxSort\":103,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031252086.png\",\"name\":\"坚岩斗士\",\"phantomId\":390077021},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"hxx\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031570963.png\",\"name\":\"呼咻咻\",\"phantomId\":390070068},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"hslg\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031140317.png\",\"name\":\"寒霜陆龟\",\"phantomId\":390070105},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"kcc\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716030833398.png\",\"name\":\"咔嚓嚓\",\"phantomId\":390070066},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"slz\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031420517.png\",\"name\":\"碎獠猪\",\"phantomId\":390070075},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"zyys\",\"boxSort\":103,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031553238.png\",\"name\":\"奏谕乐师\",\"phantomId\":390077022},\"star\":2},{\"maxStar\":4,\"phantom\":{\"acronym\":\"flo·lf\",\"boxSort\":201,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780548211.png\",\"name\":\"浮灵偶·蕾弗\",\"phantomId\":6000065},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"flo·lt\",\"boxSort\":201,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780234939.png\",\"name\":\"浮灵偶·莱特\",\"phantomId\":6000066},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"dggz\",\"boxSort\":203,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780378529.png\",\"name\":\"毒冠贵族\",\"phantomId\":6000076},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"yszl\",\"boxSort\":104,\"cost\":4,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031148133.png\",\"name\":\"云闪之鳞\",\"phantomId\":390080003},\"star\":2},{\"maxStar\":4,\"phantom\":{\"acronym\":\"rrlj\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031097315.png\",\"name\":\"热熔棱镜\",\"phantomId\":390077012},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"lrx（zx）\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031470942.png\",\"name\":\"绿熔蜥（稚形）\",\"phantomId\":390070078},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"yslj\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/
```

======================================================================
## 会话 135
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/towerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":true,\"seasonEndTime\":1611931674}",
  "success": true
}
```

======================================================================
## 会话 136
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/moreActivity HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"floroRanch\":{\"animalCount\":{\"count\":19,\"total\":59},\"mapCount\":{\"count\":58,\"total\":109},\"reward\":{\"count\":4,\"total\":16},\"sort\":11,\"title\":\"幻梦游园\",\"toyCount\":{\"count\":39,\"total\":50}},\"honamiStory\":{\"itemNum\":0,\"items\":[{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351655637.png\",\"itemId\":87505001,\"quality\":5,\"title\":\"娇小库洛洛\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351867503.png\",\"itemId\":87505002,\"quality\":5,\"title\":\"索拉里斯之星\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351970522.png\",\"itemId\":87505003,\"quality\":5,\"title\":\"不对劲游泳圈\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351768001.png\",\"itemId\":87505004,\"quality\":5,\"title\":\"纪念品：隐藏款波仔公仔\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351191178.png\",\"itemId\":87505005,\"quality\":5,\"title\":\"小型虹音塔\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351639917.png\",\"itemId\":87505006,\"quality\":5,\"title\":\"纪念品：工艺风铃\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351275437.png\",\"itemId\":87505007,\"quality\":5,\"title\":\"纪念品：波仔灯笼\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351477580.png\",\"itemId\":87505008,\"quality\":5,\"title\":\"波子汽水三十周年款\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351231700.png\",\"itemId\":87505009,\"quality\":5,\"title\":\"纪念品：波仔博士罐饮\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351988245.png\",\"itemId\":87505010,\"quality\":5,\"title\":\"海盗船模型\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351481932.png\",\"itemId\":87505011,\"quality\":5,\"title\":\"樱花伞\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351928703.png\",\"itemId\":87505012,\"quality\":5,\"title\":\"鱼旗\",\"unlock\":false}],\"level\":0,\"maxItemNum\":12,\"sort\":13,\"title\":\"穗波怪异物语\"},\"permanentRouge\":{\"maxScore\":39000,\"score\":0,\"sort\":10,\"title\":\"浸梦海床\"},\"phantomBattle\":{\"badgeNum\":0,\"cardNum\":0,\"exp\":0,\"expLimit\":0,\"level\":0,\"maxBadgeNum\":0,\"maxCardNum\":0,\"sort\":9,\"title\":\"激斗！向着荣耀之丘\"},\"phantomBattleRecord\":{\"cardNum\":0,\"cardTotalNum\":109,\"exp\":0,\"level\":1,\"levelName\":\"入围选手\",\"nextExp\":100,\"sort\":14,\"title\":\"荣耀之丘：激斗重燃\"},\"trapDefense\":{\"high\":{\"count\":0,\"total\":9},\"low\":{\"count\":0,\"total\":38},\"sort\":12,\"title\":\"潮蚀模拟\"}}",
  "success": true
}
```

======================================================================
## 会话 137
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/motor HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"motorExp\":0,\"motorLevel\":0,\"motorNextExp\":0,\"skinInfo\":{}}",
  "success": true
}
```

======================================================================
## 会话 139
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/nameCard HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"cardImage\":\"https://web-static.kurobbs.com/adminConfig/156/cardImage/1759043597359.png\",\"cardStyle\":\"启程\"}",
  "success": true
}
```

======================================================================
## 会话 143
**请求**:
```
GET https://api.kurobbs.com/aki/roleBox/akiBox/navigationConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"configList\":[{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260378942.png\",\"link\":\"https://web-static.kurobbs.com/growth-calculator/index.html\",\"navigationId\":704,\"navigationName\":\"养成计算器\",\"priority\":70},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260819810.png\",\"link\":\"https://web-static.kurobbs.com/resource-briefing/index.html#/home\",\"navigationId\":701,\"navigationName\":\"资源简报\",\"priority\":100},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260607821.png\",\"link\":\"https://wiki.kurobbs.com/mc/home\",\"navigationId\":702,\"navigationName\":\"WIKI\",\"priority\":90},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260213449.png\",\"link\":\"https://www.kurobbs.com/mc/map/\",\"navigationId\":703,\"navigationName\":\"大地图\",\"priority\":80}]}",
  "success": true
}
```

======================================================================
## 会话 146
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/newTowerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":false,\"reward\":0,\"totalReward\":0}",
  "success": true
}
```

======================================================================
## 会话 186
**请求**:
```
POST https://web-sentry.kurogame.com/api/12/envelope/?sentry_key=bc72eb29f0e4405da5a335813bd224f2&sentry_version=7&sentry_client=sentry.javascript.vue%2F7.87.0 HTTP/1.1
Host: web-sentry.kurogame.com
Connection: keep-alive
Content-Length: 183718
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: text/plain;charset=UTF-8
Accept: */*
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: cross-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Referer: https://web-static.kurobbs.com/
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

{"event_id":"6e257927cbdb43f196312bd81590a8a0","sent_at":"2026-12-16T04:14:29.529Z","sdk":{"name":"sentry.javascript.vue","version":"7.87.0"},"trace":{"environment":"production","release":"0.0.3","public_key":"bc72eb29f0e4405da5a335813bd224f2","trace_id":"e4f05be5325f45a29ffb58a6b776f469","sample_rate":"0.2","sampled":"true"}}
{"type":"transaction"}
{"contexts":{"trace":{"op":"pageload","span_id":"a6ca746d2b1e7b04","tags":{"routing.instrumentation":"vue-router","effectiveConnectionType":"4g","connectionType":"wifi","deviceMemory":"4 GB","hardwareConcurrency":"4"},"trace_id":"e4f05be5325f45a29ffb58a6b776f469","origin":"auto.pageload.vue"}},"spans":[{"description":"Main UI thread blocked","op":"ui.long-task","parent_span_id":"a6ca746d2b1e7b04","span_id":"be31f65ccc4d96ae","start_timestamp":1797394466.1598,"timestamp":1797394466.2248,"trace_id":"e4f05be5325f45a29ffb58a6b776f469","origin":"auto.ui.browser.metrics"},{"description":"Application Render","op":"ui.vue.render","parent_span_id":"
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "id": "6e257927cbdb43f196312bd81590a8a0"
}
```

======================================================================
## 会话 190
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/refreshData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": true,
  "success": true
}
```

======================================================================
## 会话 192
**请求**:
```
POST https://api.kurobbs.com/user/role/findRoleList HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 83
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43&gameId=3
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "achievementCount": 41,
      "actionRecoverSwitch": false,
      "activeDay": 19,
      "fashionCollectionPercent": 0,
      "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
      "gameId": 3,
      "gameLevel": "28",
      "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
      "id": "4770176",
      "isDefault": true,
      "phantomPercent": 0.041,
      "roleId": "10**28",
      "roleName": "星**子",
      "roleNum": 9,
      "serverId": "76402e5b20be2c39f095a152090afddc",
      "serverName": "鸣潮",
      "userId": "25**43",
      "widgetHasPull": false
    }
  ],
  "msg": "请求成功",
  "success": true,
  "traceId": "91011af8-6664-42d4-b456-68e35b4a0817"
}
```

======================================================================
## 会话 193
**请求**:
```
GET https://api.kurobbs.com/aki/roleBox/akiBox/modelConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"configList\":[{\"enable\":true,\"modelId\":10901,\"modelName\":\"日常数据\",\"priority\":8},{\"enable\":true,\"modelId\":10902,\"modelName\":\"我的资料\",\"priority\":7},{\"enable\":true,\"modelId\":10903,\"modelName\":\"共鸣者\",\"priority\":6},{\"enable\":true,\"modelId\":10904,\"modelName\":\"挑战数据\",\"priority\":5},{\"enable\":true,\"modelId\":10905,\"modelName\":\"探索数据\",\"priority\":3},{\"enable\":true,\"modelId\":10906,\"modelName\":\"数据坞\",\"priority\":2},{\"enable\":true,\"modelId\":10907,\"modelName\":\"工具导航栏\",\"priority\":1},{\"enable\":true,\"modelId\":10908,\"modelName\":\"科考摩托\",\"priority\":4}]}",
  "success": true
}
```

======================================================================
## 会话 194
**请求**:
```
POST https://api.kurobbs.com/aki/widget/getData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 112
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
token: <REDACTED_TOKEN>
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

type=2&sizeType=1&gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": {
    "gameId": 3,
    "userId": 25**43,
    "serverTime": 1797394467,
    "serverId": "76402e5b20be2c39f095a152090afddc",
    "serverName": "鸣潮",
    "signInUrl": null,
    "signInTxt": "已完成签到",
    "hasSignIn": true,
    "roleId": "10**28",
    "roleName": "星**子",
    "energyData": {
      "name": "结晶波片",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/energy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 126,
      "total": 240,
      "refreshTimeStamp": 1797435365,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "livenessData": {
      "name": "活跃度",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/liveness.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 100,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "battlePassData": [
      {
        "name": "电台等级",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1,
        "total": 0,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      },
      {
        "name": "本周经验",
        "img": null,
        "key": null,
        "value": null,
        "status": 0,
        "cur": 1700,
        "total": 12000,
        "refreshTimeStamp": 0,
        "timePreDesc": null,
        "expireTimeStamp": 0
      }
    ],
    "storeEnergyData": {
      "name": "结晶单质",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/storeEnergy.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 480,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "towerData": {
      "name": "逆境深塔·稳定区",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/tower.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 12,
      "refreshTimeStamp": 1799006400,
      "timePreDesc": "深境区",
      "expireTimeStamp": 0
    },
    "slashTowerData": {
      "name": "冥歌海墟",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/slashTower.png",
      "key": null,
      "value": "未解锁",
      "status": 1,
      "cur": 0,
      "total": 0,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyData": {
      "name": "战歌重奏",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 3,
      "total": 3,
      "refreshTimeStamp": 0,
      "timePreDesc": null,
      "expireTimeStamp": 0
    },
    "weeklyRougeData": {
      "name": "千道门扉的异想",
      "img": "https://web-static.kurobbs.com/gamerdata/widget/game3/weekly.png",
      "key": null,
      "value": null,
      "status": 0,
      "cur": 0,
      "total": 6000,
      "refreshTimeStamp
```

======================================================================
## 会话 196
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/baseData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"achievementCount\":41,\"achievementStar\":49,\"activeDays\":19,\"bigCount\":13,\"boxList\":[{\"boxName\":\"朴素奇藏箱\",\"id\":1,\"num\":18},{\"boxName\":\"基准奇藏箱\",\"id\":2,\"num\":14},{\"boxName\":\"精密奇藏箱\",\"id\":3,\"num\":6},{\"boxName\":\"辉光奇藏箱\",\"id\":4,\"num\":1}],\"chapterId\":29,\"creatTime\":1716449322510,\"energy\":126,\"id\":106714828,\"level\":28,\"liveness\":0,\"livenessMaxCount\":100,\"livenessUnlock\":true,\"maxEnergy\":240,\"name\":\"星星的孩子\",\"phantomBoxList\":[{\"id\":1,\"name\":\"潮汐之遗·绿\",\"num\":8},{\"id\":2,\"name\":\"潮汐之遗·紫\",\"num\":2},{\"id\":3,\"name\":\"潮汐之遗·金\",\"num\":1}],\"roleNum\":9,\"rougeIconUrl\":\"xxxxx\",\"rougeScore\":0,\"rougeScoreLimit\":6000,\"rougeTitle\":\"千道门扉的异想\",\"serverTime\":1797394520,\"showBirthIcon\":false,\"showToGuest\":true,\"smallCount\":26,\"storeEnergy\":0,\"storeEnergyIconUrl\":\"https://web-static.kurobbs.com/gamerdata/widget/game3/storeEnergy.png\",\"storeEnergyLimit\":480,\"storeEnergyRecoverTime\":0,\"storeEnergyTitle\":\"结晶单质\",\"treasureBoxList\":[{\"id\":1,\"name\":\"朴素奇藏箱\",\"num\":8},{\"id\":2,\"name\":\"基准奇藏箱\",\"num\":13},{\"id\":3,\"name\":\"精密奇藏箱\",\"num\":6},{\"id\":4,\"name\":\"辉光奇藏箱\",\"num\":1}],\"weeklyInstCount\":3,\"weeklyInstCountLimit\":3,\"weeklyInstIconUrl\":\"https://web-static.kurobbs.com/gamerdata/widget/game3/weeklyInst.png\",\"weeklyInstTitle\":\"战歌重奏收取次数\",\"worldLevel\":3}",
  "success": true
}
```

======================================================================
## 会话 197
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/titleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"showToGuest\":true}",
  "success": true
}
```

======================================================================
## 会话 198
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/roleData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"roleList\":[{\"acronym\":\"pbz\",\"attributeId\":5,\"attributeName\":\"衍射\",\"breach\":2,\"chainUnlockNum\":2,\"isMainRole\":true,\"level\":50,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716030969079.png\",\"roleId\":1501,\"roleName\":\"漂泊者\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623673352.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623225565.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1501,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782861290.png\",\"skinId\":81001501,\"skinName\":\"远方旅人\"},\"starLevel\":5,\"totalSkillLevel\":7,\"weaponTypeId\":2,\"weaponTypeName\":\"迅刀\"},{\"acronym\":\"yy\",\"attributeId\":4,\"attributeName\":\"气动\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":40,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716031170021.png\",\"roleId\":1402,\"roleName\":\"秧秧\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623565256.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623687694.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1402,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782547418.png\",\"skinId\":81001402,\"skinName\":\"裁羽行歌\"},\"starLevel\":4,\"totalSkillLevel\":7,\"weaponTypeId\":2,\"weaponTypeName\":\"迅刀\"},{\"acronym\":\"cx\",\"attributeId\":2,\"attributeName\":\"热熔\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":20,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716031234646.png\",\"roleId\":1202,\"roleName\":\"炽霞\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766622958591.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623200018.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1202,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782525347.png\",\"skinId\":81001202,\"skinName\":\"时刻准备\"},\"starLevel\":4,\"totalSkillLevel\":7,\"weaponTypeId\":3,\"weaponTypeName\":\"佩枪\"},{\"acronym\":\"bz\",\"attributeId\":1,\"attributeName\":\"冷凝\",\"breach\":1,\"chainUnlockNum\":0,\"isMainRole\":false,\"level\":40,\"roleIconUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_icon/1716030474112.png\",\"roleId\":1103,\"roleName\":\"白芷\",\"rolePicUrl\":\"https://web-static.kurobbs.com/adminConfig/27/role_pic/1766623041487.png\",\"roleSkin\":{\"isAddition\":false,\"picUrl\":\"https://web-static.kurobbs.com/adminConfig/90/skin_pic/1766623922819.png\",\"priority\":1,\"quality\":3,\"qualityName\":\"初始服饰\",\"roleId\":1103,\"skinIcon\":\"https://web-static.kurobbs.com/adminConfig/90/skin_icon/1735782578315.png\",\"skinId\"
```

======================================================================
## 会话 199
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/challengeIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"challengeList\":[{\"country\":{\"bgColor\":\"\",\"countryId\":100004,\"countryName\":\"演武\",\"detailPageAreaMaskColor\":\"\",\"detailPageAreaPic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_area_pic/\",\"detailPageDarkColor\":\"\",\"detailPageFontColor\":\"\",\"detailPageImage\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_icon/\",\"detailPageLightColor\":\"\",\"detailPagePic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_pic/\",\"detailPageProgressColor\":\"\",\"homePageIcon\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon/\",\"homePageImage\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon_two/1783652611738.png\"},\"indexList\":[{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1794443966766.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1794443749711.png\",\"bossId\":33010,\"bossLevel\":60,\"bossName\":\"天傀劫煞\",\"contryId\":100004,\"difficulty\":0,\"sort\":111},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1787185812719.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1787186496290.png\",\"bossId\":32010,\"bossLevel\":60,\"bossName\":\"万囮牢·朽躯\",\"contryId\":100004,\"difficulty\":0,\"sort\":110},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1783652817774.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1783652660456.png\",\"bossId\":31010,\"bossLevel\":60,\"bossName\":\"达妮娅\",\"contryId\":100004,\"difficulty\":0,\"sort\":109}],\"sort\":130},{\"country\":{\"bgColor\":\"\",\"countryId\":100001,\"countryName\":\"同步\",\"detailPageAreaMaskColor\":\"\",\"detailPageAreaPic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_area_pic/\",\"detailPageDarkColor\":\"\",\"detailPageFontColor\":\"\",\"detailPageImage\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_icon/\",\"detailPageLightColor\":\"\",\"detailPagePic\":\"https://web-static.kurobbs.com/adminConfig/74/detail_page_pic/\",\"detailPageProgressColor\":\"\",\"homePageIcon\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon/\",\"homePageImage\":\"https://web-static.kurobbs.com/adminConfig/74/home_page_icon_two/1766629979436.png\"},\"indexList\":[{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1780554054284.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1780554650025.png\",\"bossId\":30010,\"bossLevel\":60,\"bossName\":\"无铭探索者\",\"contryId\":100001,\"difficulty\":0,\"sort\":108},{\"bossHeadIcon\":\"https://web-static.kurobbs.com/adminConfig/28/boss_icon/1780554727957.png\",\"bossIconUrl\":\"https://web-static.kurobbs.com/adminConfig/28/boss_pic/1780554045190.png\",\"bossId\":29010,\"bossLevel\":60,\"bossName\":\"辛吉勒姆\",\"contryId\":100001,\"difficulty\":0,\"sort\":107},{\"bossHeadIcon\":\"https://web-static
```

======================================================================
## 会话 202
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/exploreIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"detectionInfoList\":[{\"acronym\":\"azz\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030815569.png\",\"detectionId\":310000090,\"detectionName\":\"阿嗞嗞\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"spzs\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031095744.png\",\"detectionId\":310000070,\"detectionName\":\"审判战士\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"jyds\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031161397.png\",\"detectionId\":320000010,\"detectionName\":\"坚岩斗士\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"kcc\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031321014.png\",\"detectionId\":310000080,\"detectionName\":\"咔嚓嚓\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"hxx\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030979166.png\",\"detectionId\":310000100,\"detectionName\":\"呼咻咻\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"hslq\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031247513.png\",\"detectionId\":310000270,\"detectionName\":\"寒霜陆龟\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"cmg\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031258622.png\",\"detectionId\":320000090,\"detectionName\":\"刺玫菇\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"cmg\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030989042.png\",\"detectionId\":310000220,\"detectionName\":\"刺玫菇（稚形）\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"jzls\",\"boxSort\":100,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031491490.png\",\"detectionId\":310000030,\"detectionName\":\"惊蛰猎手\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"zdls\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031120625.png\",\"detectionId\":320000050,\"detectionName\":\"振铎乐师\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"zyls\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716030876719.png\",\"detectionId\":320000040,\"detectionName\":\"奏谕乐师\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\"zzt\",\"boxSort\":110,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1719545197465.png\",\"detectionId\":310000360,\"detectionName\":\"侏侏鸵\",\"level\":0,\"levelName\":\"轻波级\"},{\"acronym\":\"pssw\",\"boxSort\":101,\"detectionIcon\":\"https://web-static.kurobbs.com/adminConfig/34/monster_icon/1716031161358.png\",\"detectionId\":320000060,\"detectionName\":\"磐石守卫\",\"level\":1,\"levelName\":\"巨浪级\"},{\"acronym\":\
```

======================================================================
## 会话 205
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/slashIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":false}",
  "success": true
}
```

======================================================================
## 会话 209
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/calabashData HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 94
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&channelId=19&countryCode=1
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"baseCatch\":\"15%\",\"catchQuality\":3,\"cost\":10,\"curExp\":90,\"isUnlock\":true,\"level\":5,\"maxCount\":748,\"phantomList\":[{\"maxStar\":4,\"phantom\":{\"acronym\":\"jyds\",\"boxSort\":103,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031252086.png\",\"name\":\"坚岩斗士\",\"phantomId\":390077021},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"hxx\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031570963.png\",\"name\":\"呼咻咻\",\"phantomId\":390070068},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"hslg\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031140317.png\",\"name\":\"寒霜陆龟\",\"phantomId\":390070105},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"kcc\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716030833398.png\",\"name\":\"咔嚓嚓\",\"phantomId\":390070066},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"slz\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031420517.png\",\"name\":\"碎獠猪\",\"phantomId\":390070075},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"zyys\",\"boxSort\":103,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031553238.png\",\"name\":\"奏谕乐师\",\"phantomId\":390077022},\"star\":2},{\"maxStar\":4,\"phantom\":{\"acronym\":\"flo·lf\",\"boxSort\":201,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780548211.png\",\"name\":\"浮灵偶·蕾弗\",\"phantomId\":6000065},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"flo·lt\",\"boxSort\":201,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780234939.png\",\"name\":\"浮灵偶·莱特\",\"phantomId\":6000066},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"dggz\",\"boxSort\":203,\"cost\":3,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1735780378529.png\",\"name\":\"毒冠贵族\",\"phantomId\":6000076},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"yszl\",\"boxSort\":104,\"cost\":4,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031148133.png\",\"name\":\"云闪之鳞\",\"phantomId\":390080003},\"star\":2},{\"maxStar\":4,\"phantom\":{\"acronym\":\"rrlj\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031097315.png\",\"name\":\"热熔棱镜\",\"phantomId\":390077012},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"lrx（zx）\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/35/phantom_icon/1716031470942.png\",\"name\":\"绿熔蜥（稚形）\",\"phantomId\":390070078},\"star\":1},{\"maxStar\":4,\"phantom\":{\"acronym\":\"yslj\",\"boxSort\":101,\"cost\":1,\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/
```

======================================================================
## 会话 212
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/towerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 67
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

gameId=3&roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":true,\"seasonEndTime\":1611879416}",
  "success": true
}
```

======================================================================
## 会话 217
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/moreActivity HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 74
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"floroRanch\":{\"animalCount\":{\"count\":19,\"total\":59},\"mapCount\":{\"count\":58,\"total\":109},\"reward\":{\"count\":4,\"total\":16},\"sort\":11,\"title\":\"幻梦游园\",\"toyCount\":{\"count\":39,\"total\":50}},\"honamiStory\":{\"itemNum\":0,\"items\":[{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351655637.png\",\"itemId\":87505001,\"quality\":5,\"title\":\"娇小库洛洛\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351867503.png\",\"itemId\":87505002,\"quality\":5,\"title\":\"索拉里斯之星\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351970522.png\",\"itemId\":87505003,\"quality\":5,\"title\":\"不对劲游泳圈\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351768001.png\",\"itemId\":87505004,\"quality\":5,\"title\":\"纪念品：隐藏款波仔公仔\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351191178.png\",\"itemId\":87505005,\"quality\":5,\"title\":\"小型虹音塔\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351639917.png\",\"itemId\":87505006,\"quality\":5,\"title\":\"纪念品：工艺风铃\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351275437.png\",\"itemId\":87505007,\"quality\":5,\"title\":\"纪念品：波仔灯笼\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351477580.png\",\"itemId\":87505008,\"quality\":5,\"title\":\"波子汽水三十周年款\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351231700.png\",\"itemId\":87505009,\"quality\":5,\"title\":\"纪念品：波仔博士罐饮\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351988245.png\",\"itemId\":87505010,\"quality\":5,\"title\":\"海盗船模型\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351481932.png\",\"itemId\":87505011,\"quality\":5,\"title\":\"樱花伞\",\"unlock\":false},{\"icon\":\"https://web-static.kurobbs.com/adminConfig/170/Collection_pic/1763351928703.png\",\"itemId\":87505012,\"quality\":5,\"title\":\"鱼旗\",\"unlock\":false}],\"level\":0,\"maxItemNum\":12,\"sort\":13,\"title\":\"穗波怪异物语\"},\"permanentRouge\":{\"maxScore\":39000,\"score\":0,\"sort\":10,\"title\":\"浸梦海床\"},\"phantomBattle\":{\"badgeNum\":0,\"cardNum\":0,\"exp\":0,\"expLimit\":0,\"level\":0,\"maxBadgeNum\":0,\"maxCardNum\":0,\"sort\":9,\"title\":\"激斗！向着荣耀之丘\"},\"phantomBattleRecord\":{\"cardNum\":0,\"cardTotalNum\":109,\"exp\":0,\"level\":1,\"levelName\":\"入围选手\",\"nextExp\":100,\"sort\":14,\"title\":\"荣耀之丘：激斗重燃\"},\"trapDefense\":{\"high\":{\"count\":0,\"total\":9},\"low\":{\"count\":0,\"total\":38},\"sort\":12,\"title\":\"潮蚀模拟\"}}",
  "success": true
}
```

======================================================================
## 会话 221
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/motor HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"motorExp\":0,\"motorLevel\":0,\"motorNextExp\":0,\"skinInfo\":{}}",
  "success": true
}
```

======================================================================
## 会话 223
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/nameCard HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"cardImage\":\"https://web-static.kurobbs.com/adminConfig/156/cardImage/1759043597359.png\",\"cardStyle\":\"启程\"}",
  "success": true
}
```

======================================================================
## 会话 225
**请求**:
```
GET https://api.kurobbs.com/aki/roleBox/akiBox/navigationConfig HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"configList\":[{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260378942.png\",\"link\":\"https://web-static.kurobbs.com/growth-calculator/index.html\",\"navigationId\":704,\"navigationName\":\"养成计算器\",\"priority\":70},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260819810.png\",\"link\":\"https://web-static.kurobbs.com/resource-briefing/index.html#/home\",\"navigationId\":701,\"navigationName\":\"资源简报\",\"priority\":100},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260607821.png\",\"link\":\"https://wiki.kurobbs.com/mc/home\",\"navigationId\":702,\"navigationName\":\"WIKI\",\"priority\":90},{\"iconUrl\":\"https://web-static.kurobbs.com/adminConfig/147/icon/1753260213449.png\",\"link\":\"https://www.kurobbs.com/mc/map/\",\"navigationId\":703,\"navigationName\":\"大地图\",\"priority\":80}]}",
  "success": true
}
```

======================================================================
## 会话 227
**请求**:
```
POST https://api.kurobbs.com/aki/roleBox/akiBox/newTowerIndex HTTP/1.1
Host: api.kurobbs.com
Connection: keep-alive
Content-Length: 58
did: 79075B2FABC11514D9388E3D2C1928B791D628CA
Accept: application/json, text/plain, */*
devCode: 218.194.37.209, Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
source: android
b-at: f2a57c744de843ed9f58879a93c57678
User-Agent: Mozilla/5.0 (Linux; Android 15; V**A Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/110.0.5481.154 Safari/537.36 Kuro/4.0.0 KuroGameBox/4.0.0
Content-Type: application/x-www-form-urlencoded
Origin: https://web-static.kurobbs.com
X-Requested-With: com.kurogame.kjq
Sec-Fetch-Site: same-site
Sec-Fetch-Mode: cors
Sec-Fetch-Dest: empty
Accept-Encoding: gzip, deflate
Accept-Language: zh-US,zh;q=0.9,en-US;q=0.8,en;q=0.7

roleId=10**28&serverId=76402e5b20be2c39f095a152090afddc
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "data": "{\"isUnlock\":false,\"reward\":0,\"totalReward\":0}",
  "success": true
}
```

======================================================================
## 会话 261
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394521015",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "0a661243-6191-4bf8-ab92-6b1c7f71bb4c"
}
```

======================================================================
## 会话 262
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 263
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "6411910c-7cda-4c77-9bcb-d6236dc07d2b"
}
```

======================================================================
## 会话 264
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 0,
      "gender": 3,
      "goldNum": 3360,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 12:11:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "38d5a4dc-3509-47f4-8b81-82adfd8e87ed"
}
```

======================================================================
## 会话 265
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "0f81681a-a0c7-4207-9ead-4f73a3195c9b"
}
```

======================================================================
## 会话 267
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "aa5daf8e-f4dc-4e5a-b1fe-7c78fc35f779"
}
```

======================================================================
## 会话 268
**请求**:
```
POST https://api.kurobbs.com/forum/dynamic/isRedPoint HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": 0,
  "msg": "请求成功",
  "success": true,
  "traceId": "f1fb8eeb-01ea-433d-9a5c-f240c548cbcb"
}
```

======================================================================
## 会话 269
**请求**:
```
POST https://api.kurobbs.com/user/notice/enterTab HTTP/1.1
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
Content-Length: 6
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

type=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "60ad839d-d757-4176-b46e-dc52dc642d90"
}
```

======================================================================
## 会话 270
**请求**:
```
POST https://api.kurobbs.com/user/notice/list HTTP/1.1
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
Content-Length: 23
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageIndex=1&pageSize=10
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "chatShowNumStyle": 1,
    "chatUnReadCount": 0,
    "commentShowNumStyle": 1,
    "commentUnReadCount": 0,
    "fanShowNumStyle": 1,
    "fanUnReadCount": 0,
    "helpShowNumStyle": 1,
    "likeShowNumStyle": 1,
    "likeUnReadCount": 0,
    "toolShowNumStyle": 1
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "b741a596-f509-4adc-ad03-ca64983d8b07"
}
```

======================================================================
## 会话 271
**请求**:
```
GET https://api.kurobbs.com/user/notice/senders HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/headCode/hetun.jpg",
      "noticeTime": "2026-12-11T21:30:06",
      "pointNum": 33,
      "senderId": "10013002",
      "senderName": "在下咕咕小河豚",
      "senderType": 2,
      "showNoticeTime": "2026-12-15T21:22:55",
      "showNumStyle": 1,
      "showTime": "12-11",
      "title": "【有奖活动】4.0版本前瞻 | 讨论游戏内容，赢取周边好礼！",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/avatar/20261211/c466c6b6025b4b749cdba847911c633020261211.png",
      "noticeTime": "2026-12-11T21:00:06",
      "pointNum": 0,
      "senderId": "10012001",
      "senderName": "鸣潮",
      "senderType": 2,
      "showNoticeTime": "2026-12-11T21:00:06",
      "showNumStyle": 1,
      "showTime": "12-11",
      "title": "《鸣潮：永明的烬焰》PV｜Time to Dream",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/2716d83450e0413b91785a47f8556da420261202.jpg",
      "noticeTime": "2026-12-04T19:00:06",
      "pointNum": 2,
      "senderId": "34111812",
      "senderName": "不完全燃烧",
      "senderType": 2,
      "showNoticeTime": "2026-12-15T21:22:55",
      "showNumStyle": 1,
      "showTime": "12-04",
      "title": "参与《不完全燃烧》首曝PV话题讨论，赢取实物奖励！",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/headCode/akishu.png",
      "noticeTime": "2026-11-12T11:30:05",
      "pointNum": 4,
      "senderId": "10381395",
      "senderName": "哒哒情报站",
      "senderType": 2,
      "showNoticeTime": "2026-12-15T21:22:55",
      "showNumStyle": 1,
      "showTime": "11-12",
      "title": "【鸣潮·有奖活动】参与3.8版本答疑活动活动赢周边好礼！",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/headCode/lvyinge.png",
      "noticeTime": "2026-11-11T18:00:06",
      "pointNum": 0,
      "senderId": "10381279",
      "senderName": "律音阁",
      "senderType": 2,
      "showNoticeTime": "2026-11-11T18:00:06",
      "showNumStyle": 1,
      "showTime": "11-11",
      "title": "【鸣潮·有奖活动】参与《鸣潮》3.8 版本创作激励计划",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/headCode/public.png",
      "noticeTime": "2026-10-22T11:30:06",
      "pointNum": 10,
      "senderId": "10001001",
      "senderName": "战双帕弥什",
      "senderType": 2,
      "showNoticeTime": "2026-12-15T21:22:55",
      "showNumStyle": 1,
      "showTime": "10-22",
      "title": "【战双帕弥什】「流光抛诸寰宇」版本PV上线 ",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/avatar/20260319/dab53893c87e46328698a8d5cab8e34420260319.png",
      "noticeTime": "2026-04-29T18:20:05",
      "pointNum": 3,
      "senderId": "10009758",
      "senderName": "库街区搬砖工",
      "senderType": 2,
      "showNoticeTime": "2026-12-15T21:22:55",
      "showNumStyle": 1,
      "showTime": "04-29",
      "title": "【有奖问卷】库街区3.0满意度调研",
      "type": 1
    },
    {
      "icon": "https://prod-alicdn-community.kurobbs.com/headCo
```

======================================================================
## 会话 272
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20261202/2716d83450e0413b91785a47f8556da420261202.jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
����	Phttp://ns.adobe.com/xap/1.0/ <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.6-c142 79.160924, 2017/07/13-01:06:39        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about=""/> </rdf:RDF> </x:xmpmeta>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 <?xpacket end="w"?>�� ,Photoshop 3.0 8BIM%     ��ُ ��	���B~�� � 

#"""#''''''''''		
			!! !!''''''''''��  }�� Adobe d�   �� �� " �� �                          !1AQa"q�2��B���#Rb��$3r��C��4S��%csD���&5T���6t��'E��Ud�  !1AQaq"��2B����Rbr�#3���CS��$4��cs�D���T�%5����    ? ��!B B�� !B B�� !B B�� !B B�� !B B��y��99����sYZ�C����ށy�u���<��|.#5�#���z'�uA�� ����u����Ɖs�` 7$��3�n�g��7/42�D�b�X;9����ֵ
```

======================================================================
## 会话 273
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/headCode/akishu.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   D�H�    IDATx����Gy�_Uo���{��F��* "J�$�-c�}������}��	���������̑LH�7�N���oNU�������F��v��C}W�����~��WO=RJ���p�����������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������p8[.�������l(��4�ߍBgi���R��7�8������\@�4�� 
���;ݶ�v��D)�Y� ��(v㦛o�W��qp˝�yZdY��Q����n��}!PXMP@(��
 E�   E�V��f���� ��s8� �8I�$��^��w=�x}�1��L)E��{b`��LG��F�3Q�
}G�,/�Lpq�l\�9�����qǡ��\&����I�	�A �2��H(=�\�qF&8 *�����p�B}��6~�9w�I�I����m�n��w�8 ZO)�h�Ϲ������I9Ƙ`@�(ɪf�jYRTݰ�R�T��������C�n��#�_y���ŝ�K�&I%Q��;�n�w:aP��9���<p��v���b�)'8��
��h�nڒ�2M�+V�fZYU���*U�b �,˞���=���ŝ�β$�8�=���x��w)%�<�A�\�i�k����(�!� 0s�*˲����\5튪��ZRWe�wӮ�a��	�s����ٚ��(ʒ8����tC�)<�A	���w���LY��@$+�fX�����r.�UͰ:���!�X5,Q�)%
�dQ���߁����;g+�
EIG������(p�4af9!�,�<�	 (,��v���L�3�櫑OYV�PMV4ݴ�R�,Wu��S��gY(R����D	�eI��w��ŝsI�"�i�D���t�Kn���ȝ,�$ 1s��V9B���9�<��4���nZ��U�VY���]��+����˪&+J�1&�����;� K�8��|��i:�N���c
`a�3�!!��1����R�|,DEE3t��|f�b������.�ӯ�^� �(V��u$Y�xw�F�ŝ��`��$L��w����w���QIJ��HFd�ra����R��3QG)�����]n��g�,U��<o��[	e1�������N�gCr6
.!$�â�KI�,�N���,��EP�g!B���s�Ng>�� (˪����2w�U*|,�a	©[t�������WDA��	q��	�΅��;�����C����t[Y���._	x�|�$����R���X ���(�PHͳYlˮZ�a�D�������?}ؾ@��3�s�NGQ��	��(ð���s���ιDQxϗ���j Z�9Zu�Е�p�Z���)��()�����h�nZy�K6W�ӭ�<�|#Z�{T�ۛ>: R5=@���[θN��;g#��ι�����,�U]���<Mq5%cB�B!�4XK��JUӪ��~�՞��?��an�Bgff����,I���"�f) ��/��w�E �=�s=5���}J�ZZ�eWU�<�B�S��b<�b�LMM�a��*B����y�kS�S�l\�9Y�?u��ncx��jX����h
e_\j���"����������ؤL����������^,gk�ŝs�7F[K�(q�����5�s���6Hl-v:}t���+�"��L�����F��2wj)��'wΆ�ŝs(ׇd�,+j�2 {V�|���f�;�t���	���A1����519���R�f�눀 ��n��Χvp.0\�9�J���0�b��Z�򙗱�G�;&dfz��Zf��\��8�������1I�*JE��eY�\�9.�gJi�9�Y��{�8IA" K⨵4��t_��`w]��ѩ8���)!$�"U�&'���Q({��h������0�Ë�8[.��i/wfNx���MB�d��7��:�� ͅ�+�{.�s�|Ӛ�p�Q����� ���c@�,M���	ĺ���$I��wz��@Ap�K8�$\�9B�$��#O>r�������e8V$EK�8�"
Å۽�n�Q��m^J{EG��<�[Iv�4�"I�v��U)����gƴ+��� f����_^2�;t���	A<m7J���ι�DQ8������{����*��T�C$ A@� d�d)�7 ����ST���O��7�Y[({s�57; �t�ɎI��˕��II��8�R5o(��v�,���>���/���^��+n�ib�U�r�r-�l���yZ��R�e��>r��~����WC$���D	�Dh�(8��$�!$$q�8?oU��C�[6>����"v���ѣS�^�Hvd��(��OL6'�'��6K�!4Kb�2P���V���1���IJF�\}��o��ktޜ�s^@�	?=��βg$K1!Y��&IN�eq����,����b�EbH* A$�CZ�`2���YH�Hӕ�`+Y{�Y��R}BD��K�ZղlM�N~tC��Ys����y�Q���Q���(��f�S�0&�m�5�)�A��w��i �$+��>q��G����T&L�"

2JK�/��^�{﵂�my�9�-��Qp��6.i�	���I�$��0��$L�9Giei��4�H�#H!�NX�ڼ�W��M3,J���0-����i�OJ(Ŭ_o�I�**%�m$EFq�ιs�3�,ˊl�V�Z�J���"��/�k��:c'c�gpHL
```

======================================================================
## 会话 274
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/headCode/lvyinge.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ             acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C �� C�� ��" ��           
	�� U 	 	
!"1#A$2BQ3�%&CWXa���4RY���Tbcqr���689swx�������                 ��                 ��   ? �?q�q�q�q�q�q�q�q�q�q�q�q����ν�#����9_�����+az��tYIw�)\{��z�N})J����)�ԅ�8Jѕ
q�?�O�_��dD���Ύ�ß���l9����3�~a@`���c8�1`����YmC�چ��SzoI���߲[�b~1�I"�q�.����������E����~l7[�g33�g
q΄�t�����Ź�ًC7�{���ŢC�Vm2��; �F��s���b��R�e8JS>O>�~�ϖ
������x�P�����Zm潶2�ަ<��4�������q�&|�RR�AU���kY��J°�� �y����|y{�������1���]��a*��c��+��&�٥���z�����=?~��ǧ��7tl��W��쭕��ܗ��GE)�:�IhV�KNr�0�%���m>�qIVP�ㅛ����a�5ޜ�2���GĞ���i�-+}s�RmQ��%a���vU�bR��P����=8\^��m�XJ\s���;j�s�������c8��+،�>�'�<����a�)k�m3�� |#@l�W��?���KqY� �����X�y'�?U���l���H"e]
¤v��S؜��/)�	���C)}�R�-�i�=�y���)�lLb~#����1�G�L���r��_����n[vC�;��]�߷�!�>=;�'
Q>�����.��v�m���s���o¬'�VR�p�� J��c8ũ?֮����:vV�ׯʳ���-{}}~E��ϯ�8��ϯ�����URi$ኽ�P��1���{E�nƘ�XJۓ����莲�M}>�S����}�ֿT�WNv�)�u�aP��l�o/>�Tj-9�=�O�R�Y����=3�%D��"͍"�U�z4�\��J��K���8�c�JN3� ��?:;����/���MK���D�xi�O�{�d�fJ�M�U}�t���+ˮ8>.J��{R��f��NϏ&@�k��fE�|��p�qMDv"f��GT�zu�g7�s�����3��.8�W�(9�q΁����[����u�E*S��}v�k6�H}�g���-�0x�	����+�����\<+±Go}&�I(�+Dv��_q"�ۚ�-�q럍�V�iJ2�a8���5N���3��G��!
9�����y.�_y.�X��To{�wWlCL}�}s��g������@
��V�芹Y��t�z�؞��ȭ����������%��{��z(Q2ã.��e�"�ˌ�R�4�ӌ�c���8�8��8�8��8�8��8�8��8�8��8�8��8�8��8�8��8�8��8�8��f�e��T��N�m'�48j� ���?��C��,��g�Qa�y�3���x��I��N�o��vp��k�xb^A�Żt����[j�tp���ka�.6� ��$Ҧ�+g2�~�����zݝ�#dEZ�D�7/`��g��iz�h���ַ���9D������Ab�������S�8��:F�:�W��]ki��~����'�(.]�:ۇg݌*E�jRs��-� ��I]f�Q�^4K'q{c�̊�g��Q�t�n��LrW�\S6C²��nɁ_�Mi�z����Z�.�}V�c��s�:)�Rm{7y<�e�B�����DHmYy榚�ɏ��:d{
}��7����g�9��.�l��S�f�#P+ǣף����Ѯi�����Kb$LJ AW"左�s;3!3w7����
�Dc�Nl���3�`Gd�K$c���U�}T�]NV�+���4|l�,6�ߟV�2��S<�wU��������y�N��*�=���ܦ��Ѓ��>,:���!�I<^H:ޯYA�K1�'G���X�o�%��#<۬ǖ�c�϶d�a�Syų�2\��&t�3$)6��vC�m���(˯)ne��l�����HCh�������	yO�3%�	��jQF��$0:J�����j3C���k��{.!�a5/�����gZ�?hn��n����m����4s[&�k��i(D��*isF����y?j���S��:�Y���D4pK��&���/�|s�m�\��N���YCG4��aƣ3�GC1�IMb:Ur�^��ֶm��ڥ���ȏ!��dL�I3�:�Mp�����^��_�eX\w2�xݶz�5�I�S�9YZ�D
�e!O8�����ʤ6�2��}XϮU�����*��tC�إ`��HS�{c�g�hF!�[�(�eC�V�b6[C8�S�r��Ŭن�c5Q{FQ9�Uu�W�o
```

======================================================================
## 会话 275
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/headCode/public.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR   �   �   �X��   sRGB ���   gAMA  ���a   	pHYs  �  ��o�d  ��IDATx^ԽxT����?��=�
�
�:Ж�R
5�@)m����=	qwwww��{HBH�`�ݵϷֻ�Lf����s�}]�5�g�d�������Ǐ�?��O������[=�y9z^(4	!���Tj�2�hT%`�q
�'z�������8�->-��.:������Ù���$|��gx����To<��Sx��G��?�?�ߟ7އ�}���4�w��/ c�'jQg���YѸ2�W����'HG���svA�9x������׮]�z�
�؏��,�F����8y�8*RP�� �E�y�r�J�E�4)��y�|��{*�
5T�A5�(�MC��+�,�I��OϗhW���ZR'���t,��ҋU���������P�|�RQ��DKaZ���h;��4�`�kiÅ�p��U�冷K�/ -4�>��g���3����-%-����"��[�a̫c�N�w��~��.�Ͽ�s����s]�t	�V������ǟD���,"I���j�T�f)h2�@ъP�U�[�ca��E�v�9�U��#�`ƻ���k_��������`?���V�: =�xv����<	��ih4JCӬ�Zt,:,9���DӔ|�y�=���p�h��v��u�Ռ����V�[7n���3�N/DUz�2��-�^Ff��j���z��]���,E�������)����ؖ]���J4�Tݗ��T"���q�^�W��?��^FC=V{��\P�=�;�Z�+v�p�^�U����HU+iN��ճW�_��v� j4���y����򫸲�$F.���O^���x}��C'�����?�?��?������&�����'�о�ԧ{O�ovB��HRe�j�8ԚQ�����(œ�q� �c�95H���h~c�0�t���O���Gx��W)�{��Gǣ��,r?C��=�ȿ0���(3��>�4�[	�J�\xP��b�ึ���9��O>���{�_����ϡ,)��t\8}R<w��U�0
�@������A��=�3��������6H������ֆ�
�@����VQƉ@�wP��*	6M X�9�Ȥe�l)b](����m;K���*w�0e���}8BpU?>T��跼�v��-��nÉ����		�u�����3�<�
z<�O<�������4 �o�FDD�q�;jQ�.�"e�BeR�$5f�h0K��,(���܂��c)�
���,*&$b�S0q�D�zy����tfyT>�����g�F�'�`�3K�Tl����M����BY�6e�c�[`5f�s�_@�*ғ�RU�[7o�����T���/���fz�>d0���)��:�! )F-���,��"%�@)�����|9t�q�2�Q�r*D��st���؞W%�Ύ�ZQ�Ż����k��D�9����v��>�2%>F�0Y� 1JUZ>v�4I�Ti�3�R�*����wҺ��!KLq|�n|2�_��}�7z���O��տ��o�?fi����%�)���� /�����;������U���$�A� �n�Ag�$�NNY�3����� 93�v��Q�5����y/u}	���YQ������W�y�_�`�O�Pe�%^<��&�� )[��s�Q�E�P��������d��������* v��Q&o'���/BqB6���^~���P��eW��/|D\:���mh�gO��:��̂2E�F�ť:��9`9��G%!��
�������[�ᬫG�-�Z�
�$�u�a�q=�l�ӖͰZ��+���&05E���l�liM��(*�bݼ�Mރ��
���`�x}o#��������:�R��YGD��*J��r��:�r��"�oť����q�����#�f?/@��~�}|�����-������O�������%�i�����ѿ�oP�?�����DD��}H{��Y$��H&rf���#
�2�������O�o�~��Fb`����d/��2�O��6��אg@gu�2M���ti$.�?$ a���E
����N���3��S ���._p�ff�u[ε�F��#=�0t��x�����;o�<A!�a1iyd��䲅��c<2�c�ob�H
Ҋ�t�7P�#�\5�U"'<N6�n�jD��A���2�I(�O����m
�}��,�+��h���D�$"��S@ʋ�Gn)29�1t�h�d>�f�u�A^t� �3� �`-MT ��N7"�������P+��0K��o��u��2	y���Gn_��+���hS3��p|O+�:�ej1L?YL`��A=��/㹧��3�~��(������u�Ltڎ9�1c�h����oB�y�Za@:�u:��o�BӴB2�d/r^��*G����6d
ƾ6C��2��~���G��Y��G�C�CS��z�T4���pe��"�`�^xGfmG��?Ν8����8�v�F[p��E\i=�3;N��|���)�L�&�0����EP�(Q�a'@�R`�z�hA
�����V$�zcq#.��Bn`r# �����]����"-0��O2�)��V �&~�F`��u���I	�I91�,���N�=Id�:�{���e�/�`fI�i�Qҽ��Deܞ�F2�T�U�>d�.�dV�,%A����+8ڼ՞I(������./8������ك%�MZ�s���_~��FY�ӗ�Č �K��,Bey6˜E��i>�N���R.�d@(�p	���M�O�����P��{1q���;p }�0	L�F ���yI�����	������4�݂�.�Y��EE���$����e/@�l�<���K*8X�I�R1^����H�Ū�~�����(N�¹��8�t�wG��K���ح_�uk�����ppH��3�C'7*I���prA��7�#e�D���d�L�Gej>�e��9�-��h)���o�AOh4�_�*GM����q��>�[�cP�x��.�w���K��is�����q���6
```

======================================================================
## 会话 276
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20260319/dab53893c87e46328698a8d5cab8e34420260319.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR       �c   	pHYs     ��   sRGB ���   gAMA  ���a   tEXtSoftware Figma���c 1�IDATx��y�m�u���}��<� f��Hp����)�LY�#E���)�q���I�"�UI*��ʙ��T9U�#I��82�$,��P�d�"(q�(�  ����nt7�����>g��~k�u���4�>�߻�����k��a�3ɿ�ׯ
@���}��_��?�M�=�����{��������.;1�}Fk��1�q��W�Ӿ_�n��c̽B��l#�\�]�}�:/�c<�k<M;�n1��oSCv��;e����0�x���>���ذ���>.��l��>V�k�'��vdB�;��$�ԍ��L�n�=q��o�)�Ɗ&֧I�LEF�*{���)�s����Dֽ�#�;����h �:�h�%p���"��2�d}ŀ�{�p�K�_���a���G84=20����ݍO�'��-�C��������۵�a�Ȟ�2yl��8��9�;� ����J��M(���75�E|]c��u����D|�X9�ڳ9a�o	�&��0eш�Y������ǸB��M��Q�m��p_e���x�x�p�ǐ�_'�`c���y��w�g`�@���N��p����E
1�v�iƪ(h؝�D�,Z��'ԥ���ㅎ�4I��>����4e��SQ���⤯y�ك� �?�oR��7�b�eڏ���6�o�l�y�����`�xF���1�)�X�,Dأ�t�6D�$�Ɇ��R�t�ꬲ󙰉�q���Nclf	������ s��餔��6�o��������f�IN����;I�O� ����8
�Q�ý�ħp�4�n2�F0v���|���p��qE�;]Ɯ�J̞�5pZ��1t��x�a�㹤,e��\(���G.�8:�;�fu���I���ok�3�Zb���e��.#��N�Y���$�21,�ƌQ�����%?R��:�Vm�K2q
u��5�՜�G�pX4�.��×l�Au�_�2y�y�<2�����f%^M���oA@�;��������PTV�7�%����,��a@eu"h�}r<!]S�'\�̠)�P��;I�wDhvn�2�1���$"��ó�3�,��4�<���auV�*��΀�	dį�=�baȫ�H滵��I�5ȑ;���)�L��<�#�W���p��:����
a8@��yL!'�s%�D<��E��c��ظbcd�5�x03*ƛ�b�Y]�0�Ge�!����wB"�c��b���xN�˪$GU�{�V��'a�Q��P��'a7Sop����͠��ƃrx�^	�6�1]Yᭂ����J&���.{���#0M�xQ#��Z�k%�3��4ɠf�$f������V�-\X'V�	��]���Dw��I��LL���c�cK����~��L�A��fj�Ľ��1�O���lҀU׼�$��{�BENLo�4Cx:��#�y��	�P�<"xX �i-��~I��%SAZM�38��r�	�����%z�D�_��Q���K�Ŝ�g�(�Kg���g��Y�J���8b���Ϋ��&�Hke6��+���Λy0��dJ̚ m��o"���\zKd��1l�抝f�d&|�'����L혴��Sf��A�1�ʪCxf1�O�e}b&	�{�R.�%�'@�.#z,�����s�Nd�&7���#��1�b�Bi�����W����B��
���M:	L�L>�-b�v	�2�8?� Nj�1/60t�w�H�Bq�u��r�kx��"�FQ�A�<�\]��`�;f(t�st')������L�Vm�ԗ�"1��ۻ�U\(Ƈ��#��^�b�+�S��2>'f�N69p�9�f��r��K�'�p�����z^�����∄��@�eF�Y�h|�%JS�3$f! �Yfb۩��H�T�f� �\�7j'lm�
RP�m�Ce�4
�I�p�4��^��m&H s(�i�# �1o�_�+D�$t�k��������^���H&�EbnOV���c3X�(�!Z��A �^��p�f|���
��Tw��c<�� t�#��j�I;V�H^�Z.�S�V��5$��X,H��"�qY�S4X�$O7�_��#(S�Q��q<�ъ�P1�*&��V_l"���d��;c�ڙℚf�o�wc̙�ɮ$#.Hq
y�	~���!	�3^����k|j���|V���	"�j�X<q��1y�"��p/�� "N��J�y[1���ʮZ����=|��}������$�P�1�-�Y/Y��c|k����1k���B���:Ehq#��M�+<�{�xO�*�W�wNX9�j�(� p��P�Ԗ�"Ŕm�!ahJ�T<�'�C�����N�$��A�0d�]�"�J�&	�iׂ�ؕP1y���ZX�d��
^��Cd�kBȞ�"!�y3
.�^�7��q4�<��F� Kp�I���1HB8N#�2����`�!j��a�7$D��Hƿ����x�-�s�.@c(�4� ��݆�r�D%�0���SB�=�G��y��q'&.�J�{d]/z��Jj�qQ:�2cj��Ќ�S7�m���&<3oSN��OOI�G��tJ�m�g�5$Nv�k ��E����Go���A*��y �o��$����'�U�҄�z֌`�pVbI�ZO�8��q�%�*xcY��ç�;�_!*��f@�M$��1��P�$2�VB
BI|3���%��B%$MJD���ë�@`7����jy:��}9�p��t}\aS�'�ȁ��ԅw�qcF���_v̚�j�t�����U��m� ,;�J�4�Ʈ�H+F2=���(��Eњm��C�Hp��A�) n���Ϝj���$�����el(�+�[R$Ϙ�-� ���*H�Z�u�nL���)��p;���ᷡk)x��f%�vbH��T�>-I���mC凉�,~��1��C$�z)�(��k*N��	���"���T����'E�lI.H�V�b�T�졹�K�_�(��,�
�Z
```

======================================================================
## 会话 277
**请求**:
```
POST https://api.kurobbs.com/user/notice/enterTab HTTP/1.1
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
Content-Length: 6
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

type=0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "df35d1a0-e441-405b-87b2-fbf3dabc42cb"
}
```

======================================================================
## 会话 278
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "73d4139c-480c-455d-9876-bfb97d34a8b6"
}
```

======================================================================
## 会话 279
**请求**:
```
POST https://api.kurobbs.com/user/signIn/info HTTP/1.1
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
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "continueDays": 2,
    "hasSignIn": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "41268fda-c59f-4731-a167-aa59f6b3973f"
}
```

======================================================================
## 会话 280
**请求**:
```
POST https://api.kurobbs.com/forum/dynamic/isRedPoint HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": 0,
  "msg": "请求成功",
  "success": true,
  "traceId": "82ed8f91-5d13-4277-9d43-8de19454b202"
}
```

======================================================================
## 会话 281
**请求**:
```
POST https://api.kurobbs.com/encourage/level/getTaskProcess HTTP/1.1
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
Content-Length: 24
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=0&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "currentDailyGold": 30,
    "growTask": [
      {
        "completeTimes": 0,
        "gainGold": 240,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "关注3名用户",
        "skipType": 3,
        "times": 1
      },
      {
        "completeTimes": 0,
        "gainGold": 80,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "首次兑换奖励",
        "skipType": 5,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 120,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改头像",
        "skipType": 1,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 60,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改个性签名",
        "skipType": 2,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 200,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "累积社区浏览3分钟",
        "skipType": 4,
        "times": 1
      }
    ],
    "dailyTask": [
      {
        "completeTimes": 0,
        "gainGold": 20,
        "needActionTimes": 5,
        "process": 0.0,
        "remark": "点赞5次",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 0,
        "gainGold": 10,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "分享1次帖子",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 30,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "用户签到",
        "skipType": 6,
        "times": 1
      },
      {
        "completeTimes": 2,
        "gainGold": 20,
        "needActionTimes": 3,
        "process": 0.67,
        "remark": "浏览3篇帖子",
        "skipType": 0,
        "times": 1
      }
    ],
    "maxDailyGold": 80
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "add1f806-0ff9-4317-a4eb-48a4bd458f3f"
}
```

======================================================================
## 会话 282
**请求**:
```
POST https://api.kurobbs.com/encourage/gold/getTotalGold HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "goldNum": 3360
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "e2943119-42b1-49de-b12f-e21fc5cfb297"
}
```

======================================================================
## 会话 283
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394540358",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "05520806-4a29-491b-b0b2-d08dddc23290"
}
```

======================================================================
## 会话 284
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "a552a8ea-9029-42c3-ac79-f3763c49102c"
}
```

======================================================================
## 会话 285
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20261102/6483c48a181649e793e5309cbc51c<REDACTED_PHONE>.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   �/�  &iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop 24.0 (Windows)" xmpMM:InstanceID="xmp.iid:61DED853C7A611F19195D59951D783CC" xmpMM:DocumentID="xmp.did:61DED854C7A611F19195D59951D783CC"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:61DED851C7A611F19195D59951D783CC" stRef:documentID="xmp.did:61DED852C7A611F19195D59951D783CC"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>���   tEXtSoftware Adobe ImageReadyq�e<   �PLTEGpLODQ#%��ˡ��rbtD:Dzxƻɑ�����������#!*���#���+'141;˿������Ջ�KKT��ֱ�ԁs�������������A>F���j^�������WUa���_R���uj�������~����������ʿa[p۫�okt=3Tژ����ǧ�SAe����Գɏ���������MA���ߣ��j`^�v�֭��v{�������b��xf�~Iw�����V��	�   
tRNS R�}�)�����K/>    IDATx��mo��-u��J�!��(�M�-�x��ܸkx8Ew+�0��'�\�Z��$�#Í%�@Ϲ�^�ٳu�k]�Z׺ֵ�'��?~u����+��?Ϟ���?+髫���ۜ����\R~�9Eﯹnn��_՟�����up������y�.n���!����W�~���;����s:�� ��j��}��C�G >�{��)��M��S��l�&<^��a(9V���J��TJ�����)�u�5�c����
>������<������/���W�_�� �%��ځ49� �O���W��?����4�m�����ά俊��6�4mT�O�.m�mH;T�N�l���_��i�	���&�V�O��M��������1�q�y0��*p~!��uY�>n\�ܧR�f3�0�����W�O��cB/�����*� �+�j�č�����S��������ۉ�S3��x���/��i��~��ǃ��h�z.ȵvR�?�f��/>!�[�r���>5ô���o�&!������	�"�A������\9O��;���%�>��7�����rq&'/���f�����G�K��6]�?_��f<	l������rA*+<2R��-�(�?��u���c��?�������~���r
�������ȵ����0�Q�/�]�v0���z����e�&O�F;�<��[ʾi�o�_���1Jn��c�o�9��(�]������	.�d�+��:l�J�R�e�p�\ �_�u9\���T�C��SS�����&J�:�Z�\���R��m�PK����|i�b��nr��4����J�Lm���v�۷����G@����!s���RU�w1.�U���Vo�O��{H�)�s��Mvl¥i���*��o��MK��o9���Mym߿<�r����,抝����U�}`}�G�1�x�:�|+VV|lD k5"�kП�XЦ��=�v���Xrf3�@/�w�ܿ(r�/A� Jǃ2?p�t���a�5���]���mߌ�Ƚ�=���)��Vs �b��kA~��{�G)� ���1�����7eyz���(2��,�>H-G��Zt�Y��d�ߖ��0��D�P<���w�z�GE�MD���n)��f��ڡ�+u�}?5au��?|s������)%)�zf&^rۂ<yJ?���ƿT�/�v)T���E�!�&:�LCD�)�i؞<�3|��`�?����g�˯�f^��+�f����1f}ŠQ��ې�eЧ��oz�H's�G)�ٙpA�����'�:M�ݛ7{��d�b׍�b���_{�χ��78;ʹ,8;��A �V�� �s���UO�Μ�v��}�w�ܩ���L���J#P�s�#F�A�����\�v�:$=��m�4e;��s������>K~�y�9�D.C���Z)0g��a�{�w���Yi<��,Z��o{U�� W����sj�t�5���6XZ�4�����y$�S�L���p���'_��y~�dN�#��x4�\�z���1�����7a�������>F�z�[��.ȃ^��ڢ��o�O� ɛ��]�w�ܱ����}\���?��Q�f2��ѡ;�����Tz�}�r)�ـ�W����g5�8h+�8�=o���x�eQ_�..o�Z���h<��)9�ʝU~ڜ�,�	�����wQ9�;	��j�@�6�cp���@��ʐАI�6���h�D�V�*r���X���KO�|�x�v������?������q���$�����93�����"sˡ9d.�d���=���H]��$�v��N�郫[���er�3�E� ����q�A�ʒ������z���[ss��sA�p��;9�i�՛ǳs��٭i��y�������%�rZ�u/7�3/�+^���s2£0�a��Z�m/qd�?���l��zޭT!o
```

======================================================================
## 会话 286
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/newHead/aki/fuluoluo.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   �/�  &iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop 24.0 (Windows)" xmpMM:InstanceID="xmp.iid:A286F1355E0211F0A93BA0B593ACF61C" xmpMM:DocumentID="xmp.did:A286F1365E0211F0A93BA0B593ACF61C"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:A286F1335E0211F0A93BA0B593ACF61C" stRef:documentID="xmp.did:A286F1345E0211F0A93BA0B593ACF61C"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>��
�   tEXtSoftware Adobe ImageReadyq�e<   �PLTEGpLHLM���}��������GKL��ǚ�������ݒ��x��r|}���������������U_^���htt������^jj�����и��HNO���������
�
���<;=�I`�_(%&�����ٞ�����ְ��)x*4>�7W�EPř���Ҫ���9V���&9�?�Wq�ai����������ly�K-   
tRNS j��r���3�fϕ�    IDATx��ms�:���$K�F��r<������߳���C �iz��h�m�t��"�߾�H�"E�g� !�^z?����Ph��!�}zs�J�����2K(��o"������@G?};E������� ����c?_�'�_��s�3}N���N�i����'�_9��g��:!���`�A<f����{_!şR�� �I�y����j��$����|�	���O�������ܿ��$���;܎ǣ��=b���4��D�&a�������Ko�i�g�?3���4��=5u=]՞��OG��{)�+�w�*�fBJ��R�h��uE�S�~8�;��l>a�T��K�8[���������q�K�ԜI�O?0�ړ��9��n�w��}�>ֻ���;��m��i�����5�'��҃S϶+��%�c�Xn6���~�$��|>_0�N�	R>Y�%]*�?A�~�(/[��ey�m�����#*|���6�h[�횮��a�_�u�5`O���j���f �^xV.BF�d�Q�D:�m���:��V��ꦃ ��5���������l�� �Q�l�!5��X�X��]ݴ�3�뺦�Lb��Q��;�y�T�I�!���T�d���b����=����nٍ���rl�6��+�
fz�Z��G�ؘR` z^��)��{9x�V�.�0����z�ǩ=��߳��wP�Ͻi��!m�#`�
�j"ok#�V�S�����ɣ�x!4���[�xsFh�*z�w�C8_�������q�L�;l���2�@S���p����7}��~UQ�D�� |V*x�R�|ƻ��9+p�g�kI�����w�ggL{���Y !^�#TnC���Z�d��uQ��	��3�:�y�;��BO���f}
~A�����Y{��y�쿓8�g��j��Y��a c.�va�H�M���"/���ع�D�y��=��l'�- ���@����ho��.�ӄ��u�`罆<;ch�F��@�=���*���f��^�ʁ74f�Ae����3L�����,���kۮ2(���y?fʁ��-�eV����"���ġ�ׁ9��J�����ԕD␁Y�w�{*���y��g���+�������&�C'ǡ�_����4��n���$�,������+��E�(?ɳa_�:|��
�o�D	��5V�J�X�_��uN`�A�zU{P�P�d
�;�;�+��?y&lC��7B�1�20n籸�juX��*���~D�:xHQ�}�n��m�JC�$0]gwT���x|��q*��)���s��8᪠���Aw��l�ߎ��E�c�nP�t��9~��m��q^l�~HGf?y�ȫ={#�	��_gUȸ��C�=�p�׳Z=S���ꎪ�ةv(h���G����q(��6ؗ��_*��m�NcS�%��Bw��U�3�t����~L��0ST��[*{�`�*��5|��a��;5�'O��?.��������I�UB�{����� ����	�K���-x��g�^-��6��V�,���hм��?�n�D��}9&���r_M�S��y�9b�s�o���mi��^��k1w�6�{��wܶ���o�:��k焀Bcw��'���[h��@���P�6�e�)yG�q����/DLM9&i�z%�O��>p��=�kU��|}��v	��K�O��1��.-xڗ�۸%:��u.G|�V8m�MG撶�Y\5�uBiR���z��ԁ{P<mٵ����+�SJ��rvx{���ޛ@J���F�>�kǴ�N�f��WC���� �6$�	��T؀�}� ;z������!Q�i�;���9 �|�^����5�ՙ-�V��Ҽ�O��G��{�ëI��зw8��\-5݊�+�>���X>ݚC�eg�V�ۅ�h��u�f�E� a��8���^�>x|IC
```

======================================================================
## 会话 287
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/9f3ccaedcdfb480193ebe98b841b36b520261210.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��             ��    㜏ט��*��"�H��F@Q\
,H"�1�X�� )*�G�@�\
3 E@��" �@�P4T	c0'"��1�"��	��� NT��Q�;�F@cd �T#�`z)Xř]�@�B�4�	XY�GEf� (讎�\�V�ܮ�pa�#�f����)��r2���\3�s�1��� ؀���a���ȣ #����"��̊�3�Ep0������E��`H����2�H��d\����ZR=��[ʲ���Nb�S����g2}��%jgX��/.��eV�(�r����a4�`U��Mk��h�Sn�"\�v���GW7�{��,UAW43p��e8�i.�)X�F�Zh����¹��Z>��]�=إ�[�7K�gZ�9��A��g�r�OL���v8οy��h��A�n�3���҉sur�wmlja��1�s\�����{(�ns�����>n3�OL�8�]>z�����G��/@�h�C���*α�T����� X#.���r�:.1Ք�]��qj���3'-�+k'�{��.z��K[��9Ӥ4y^�QbZ�gD�q�U59�Z:�a��܆5����N�=Z�����]>o7��y���8^橚��t|��w�Eǽ�f�z�<�)���T�Wa�v�q����M�^�{y:���nuђ�M�mҳY	��ٻxR�f�0�У\r���e��ra���%����k�ճ��>���Un�r��K�Q�e�hqgH9��C6�Wh�Eq�zI�N������F�
X%@�lU�:��.J�Iv&R-�F|�T��y%hr�3�H�/V_D'��=�C�-�J񲊭i��Zb����� F@X�Xb���BXr���f��]XEtt��#e��+�	+��Z�*��H���i��Jj��<��@V�IcY�J�`K$��w?��Ϩē�F�PvP1��F� F@�	�������B]�	锑7�&;��*���P$f���R/Q��gzRǛ._^T�٤V�f��+���
�@Ƕ��!�}p&#k#bF�"fӍ��˗�پ�)|k�W s��oY��qj�VeN9��[͚�/O�{��� u��U,��zj��"�RC&��&����g��I!�d�p�q{r�Pԥ�SVΠ7���æK?l�U��g~��"�h�{6w�d�=�i|�>���q/�ӗ�)c�P�GM)R%�$�f�Y�mk>�����i1&�N�_D3J#*�YB~n�Қl��Z�7�����]ϖ�;3����^Q4� �Z��⾃g���jF��t*܈3�F�N9K�C��;�*�uU�1��!Ӑ�&kI��S�xS��8>�ȧa�B��+KV 6�b.�s�h�rΨr}f?Ls�mв�}�Щr�Ѕ3�vEmX1&���8�`}y���,t�|���mT����/f�{]-3���P��1�����+��D��2�S�k.�׌z�k3��t�b(�p��M%Y
Oʩ3��cmW�9<ދ�Jy�k-y�9ZkF6C�6$����4�LS��ȹn��&V�W��M��ѓȳr�2�+�%I3$��i`(A�\e�A��=62�L�v+LSV�d259�u�$����N������� =���zOX�Q,!8Da�E`ef$3aZ*zO�L�x��p���<r=*I��N����J�!�K,��*ԫJ�Bc��"p�Iw\��B��y���|�^���U�l���m�{#��S��|t�c�#x�p����c�Q�� �&3(.1��Z5�ާ��=�����K�!��Ϋ-g���'�]�� �a�^V0ؔ
)��~yǹp����n�k���?�_��3�W{����fJ�Z�۲�g�����IFd�?������3.
J��)�P;EhX'P����=1#�v<��no��9�Ӵ3�SxH#J6$��Su��N{kP뀙�P��?G6Unj�A��k9'�Z��f���#�Q�-�]C�4�ɩE��w��c��<� &`�#rhm7�8��N)��$Ic�mF\��a�� ��v��Za))�4}��:`��Y�y��h�V��_��jj]�>�dc��=Rj��BxO����&d�.{O���˳S:uNBJt�N&��8f
��"Q�I=�ɳ��hz������3�(d���{_'�7����y|��s<h7�%or�y�Y�������s9������
��6l�MN��eN'{��U�<�1v��!�P��ő&��'NQ�F9r��3mQ*���ٞ�1M'8����egC���yV��ldiժ�X���R�m]��/SgS�]*��^�%Ss����5�)�:�9`���Bg��
��W(L,�R��<W�V���(��7MvTI
VCp��(�j�iljr��<u�W�I�Lp�45/���k	���Ǟ��=�z�՚�6�A��:�g)�"҈��914�D��xq3�#:L�v�N�c&�ݐ�	x:M��2ͷ���44��STp�Lq���D��;]3]�;,��:L<��Z.f��Q�M,c6��H��	$'Ie(�<�T$%gs�:L��FHf��Jr���n�+���\��*!���'�����kR�Z��\��1M	2=D���̹V�����7J-i�ٙдE�IIb��<�!�A �r��m�&�3V[W67k9i����dS��a$��kZL��=N�L]�(���Y���Ь���r K�y��x�W�����Ԡ`ƃ��C�Q4�:D�!�H+����]M��-ٕ�H��|��y�*h�����DT�	:#j[��e�F�R�,@�XJ�BK���nܴy�s��6�5���ĳ�֖�-�44% 0�I�:��!4KZM4,�Z�q4���Vrj�LأD�$�鈧r*Hf���ʱf�c�
```

======================================================================
## 会话 288
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/newHead/aki/yangyang.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   ��ߊ   tEXtSoftware Adobe ImageReadyq�e<  �iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:9c9e2883-1b48-594e-804a-a1779b46dff5" xmpMM:DocumentID="xmp.did:D2A4F8E1EA6311EE94F5988AB1A99529" xmpMM:InstanceID="xmp.iid:D2A4F8E0EA6311EE94F5988AB1A99529" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:f79b1cbe-cc40-e541-bb16-fa04b0f20448" stRef:documentID="adobe:docid:photoshop:cf329613-7025-d249-b64d-99479a875170"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>Y�k ��IDATx��}�\U����egw��f7��Fz� ��&(�ATT@���6��S�>���@P�*�HB�m�f�����;s��;���lz� I�nv�έ�����׎�`��x�[0����~�F�<�6� �0�d�ϙL�i��DQd�4t�#B�$���۳����V��7������L���<���)~gDQ���E����׳��m=.���e�>��m�I7`�֞�qd~������:�䢟E��|���X�s�Ø�g�����{�?�[���������d��w�y���+@��>`އf���xG�~�>��b���Z���=4�L���C�a�����u-����f�+�c*�G��_4�d=/?��)��%(�R�w�q��d� ����?W�G����$�/������2�y��k����	4~����n�赗?q�,�Z������KbgG��G�G�;�{�B�aO�����P����0?��`8!�-BP|٭L���pј�i�j�L
�D]���l۠�;�='*-��������J�Yr�qH>H4be�3>>&55o����q�C���*9x�!(�,\Liy�����|x�1�{w�)�+c�P���84���PC/pa�F�/���N"�h����h�1|�)�?It'I�ki��XE�$!X9.�n�!I�N�k�ni�^�wL���$9��Կ	.3H<z��(kD�k'
�^�>���2�� �t�x�?#��	]׏���9�i7uR�Z>�VLN������雮�n��T�H`u$���v,ٔB_Z' �f2X��x|ޣi�IQ���	XL͖�����^P�D�r��2�ϳ�(�,A8R�ʪZ�#'�ξ8��|ql�:MN4-�;���6?m����������/�t�9�= r�����!��B����+F�{�w|�|��S9
��.��W��lk)�Yy��mѱ����ǯPl07�̏�� �u��"��v�6�3biB�<8󮨬Beur�a�m'���r����]m$���i��΍�ģj6�2��\8:m�i�;�iN;v��С�\�f0��٪/N�0d����b
߬;��_^���$��n���c����8r�pH��X��a�P��p��5��������5Y�-#�����r(���0ҧ^47ֲqn�y�=��u��b�����Y�0mG
�-{���i�;�i�&���e��
��9fŬ��x���o�t>�`<�04b��_\�AWG�	v�G�����!�KV�x]ǘՙ6+�,��4G���j�q���X�n��EX�Y�(�QS�
y������G������3k�}�%p�l�m�Fzǃ�=[�%:����r�1�;��4�9�X!�%�9h���NAŌ�N:��+o�r&n�7A���O���O,Kcsk������1м��4;N^�+ b�=iA��!Ǆ�����-� �i��b<���\�3��'p��cu�` ��HD���?o�Y�չu��K�����=+
�>z,b���;�iN{g4XW����H��}e��kn��u�pݜ!(/	��ڻxxq���![0��X�jV�C1��X !;N�XygJ�g��`��~�T�m�`P�~ln��*E�z��{'�o�,�[Q!¾^�?@c��d�z�军�B��C����&_�ٶ��~v��?��m���������w��i�;�ixVn`�i��rG����雮u]�4V�m	���ui<�(�mmx�"�r�i��-������3�n�	�o�0	�L���>���R�hv��D?6��#��3,٥�x⤪��4�Y�K�֫�e�������ƒ즿Aԍ�U�g_oY}��7��<׵��ɞ�?�J:g�4J�yM@w�ӜvX�kh��<_��~�bʅw�|�u�[���!U!�$�*��$�����V�g�zѼ.F^碥>�P���RصӍo<V�_~4�\�~S���w�6#dY�¿�������^8��	6�}���#��{vId/PPM��x`h#���#��VxB��{��OMw���}��_������|��p��9��4�9����r��:PuS�9߸
```

======================================================================
## 会话 289
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/18e1ff1d685c4fc8b7213f42c021810720261210.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��              ��    �I$iE���1:v��&��c��-��U�e���v�bR����pJ^�V�ͫB� �`�kEvB LaxUIq>w�>'��Bv�P���pD�8�ͪԨ	(���P�N���+��;JL�:Ri�4�N��e.��K���^M+����&M���N��}�d����e� Zƨ�h[ �S`��7c����i����঑\�_L�mSen�")$'k@���)'.ְc��'\���t��MJL����bkf�cy�i���M��I:��솶�f�gP��7����z�-����5�SA�%�M�GV��	�_h��`���tfvΙ;IRt++��>�iY�u j�	�LN����=���������M�\�l�o�GVH���/�$r9tI)u�/+�f杛��!Tޣ�����Z�)j�QJoA�#,�m ���2j�VѓKfvNɲtvt9UUI$�t�[ZM;��ݦ�]����4E�j0�ه�֦�z~=�]"J��7���>@�k�nz1Z���0���E�eIUD�$�a[�܎|��#0��wWde�y��P���:hɓfvC3�2HqI�mWR�������ĝ&>�_YK�1��h����{��&%V"�ŵ���"�B�okcG��:��"�CF-lC�:�SW+Pu@�����{o�Ei�$�'M���B<ծ�fvMFQC'`d�8_ABg�vv����~����뀲��v	F��?=����\��)�"/�pW�ˁ�4)���$=MR����4)�ۇ1���r�X�UsX]Շ��rTY�iFQBg`I �gJl����	'i$�ݝ��_���=�D,�H��H�Ҹi �$N����*W�5�D�v�:�\1�|��
�y���@єQ���L��Չ�3""B�� �{�.��󨴚FQM$���h��Ҍ�;8'gi;8'gc�<�YS��KYi'&@O�y�<�E�9�&��rj�U&XA�R�7^���r��>�`c�J���e��d��$�̎k>��I3��-�8�o��s�gim2l��
ݞ[J2bvq'I��I1��C��ꞵ��Pp�� +��?�!�d��.��T�=�_J5!5���V���T���<���-���o
sL�4�$z.�6�T<�j*Hpi0p<�I�f�%-��6IInΛJ2�4� t������T�z�R�LE�̽O�d˔Rrx�NPv�>�+^}�uo�*m�KT8���b(`�{��y�'��8�&T��=�wɖ��͖� �`�y����)mE4��$�R��$�t�:g�1�^+���mMs�2��~��I3��y�-�1�+1��F�)=��d��]3��p�=|�"�� t�=#����(5% X4�2C�p�1�l�M�(��pdJ`i)jQ�$�N���������OU}&��oE����,�	=�	̽j!�evp����z�u��o�ϖUٝoXa�����i�Is�����z�S�
��N!�E6���p�p��:N1�&�"Z�����S�2bI4� N�	�ؽ�="��=Z	θ���#s�3�����7����0Y���ӏ��,�t��]i�lT��u�_�zg�k�d`�!�gC���h���)�E��q�I3�=�/�3��%��!���M ggi$�;8'gb���kӦ��F���g��V�t���>O��OL.�2��](����!N]*ZE9�t>��W���RI,�d	��u�5�t���ڦ�T��q��;gI�P=Ͻɩ-|�YOIy
k9�gr�d&vv'gt�<�J�EɏG���|�i��:�����Y7�������<���d��:jՎ��@WGL;��9�%��J� oJ�Q�.����;޼�C,y+��8�8{��y�;eK��i��!���
\�J*�t�ɜL��N�	&�0'���[�鑜u�(4��ޡ�Bfe]�,w
�l�4[B�Z�I�UY��y-�'W��oZ@��g�T�!k>m��&��}���[ڢ/&C��y�y�;gO�>-�t�R�^�垽�,���;''gi� N�	�I�ޖ��%f�e�:�*�#t��8�g^\���m�g����l����Í�Y7����������S�K�5�~��כ�Qޫ����T�$�g��C���:���g��ͧ�/����d�V�u/�'ƭ�$�'d	'���UKЭ���ɝ
ڭ �"�����v�c^%'k1��l�1Zff^(��7-��!�s��㛖�x��[%����-���f�`OH�����1��#�Igv��z�O�;J+�|sؼv�&S^��lw�?8�<�|K+I0:HN���^�8�I�����pxy٣�t��^��PZ`]@NWd<��T"��m TT2��k��]r�/5��'���'d��Tt�����,gw�Tn�+���8Ieez��zuO�N�b�{�=��i$�_��P�g�&��B�S���C����c�����4��ɝl$?
�Qͧgx��� ������4��z��bu8=*����ۓ����a1,��d��L�����T�G;�f�WUs�l�W���u�>Wu7Ezߏz� �Rd�_�H�g�@�3�C�xh�$�$	�4���R�'.d�ƙ�l��I�d��"Z����+0fjY�XUU�e���#�ΒI$�$�$���þG�h������Ϛ$��^���|����o!��#��)~����Z����KH�I	�����_M�6I�j�G���Ew^��p��v�h��t�[�PF᧻���#/R4�O����I�pI ��_,��s���X�J}�%�r7>h�η��W���b�.+Ӽ�ּ�����~6�F�ˎ�<�*	,�$�$�;8?�������e�Ҍ�����ׯ�S�/O&U�����U
���*�
J���yϡ��L����� ��o��g`t��'��R#��9
```

======================================================================
## 会话 290
**请求**:
```
POST https://api.kurobbs.com/forum/like HTTP/1.1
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
Content-Length: 137
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=12&gameId=3&likeType=1&operateType=1&postCommentId=0&postCommentReplyId=0&postId=1581063653124837376&postType=1&toUserId=11307938
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "955a03fd-f4a0-45a2-a1df-fd2845dc56b7"
}
```

======================================================================
## 会话 291
**请求**:
```
POST https://api.kurobbs.com/forum/like HTTP/1.1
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
Content-Length: 137
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=17&gameId=3&likeType=1&operateType=1&postCommentId=0&postCommentReplyId=0&postId=1580661426772463616&postType=1&toUserId=25754629
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "3e9beb25-4a34-405c-9781-cf5a87f27f1c"
}
```

======================================================================
## 会话 292
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/17dafbe554934861bc5bd1a47b72b94920261205.gif?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��            ��    ���s�i$�@I$�����-����Ky�n�Jד?B���|M?do�<�t�����|��'��Z:�Α�WgZW/��S��;�O9=��e��v�z�,����y�w�]�NZ1vpу�ysfI�\T�df4�c�ϛ�i.3lR�4�f4�cLngCl���5�#[Q5��5���L���W�s����N���.�z&���罞��� ?oY�͟|���O��\�ӥƁ��}.,jw)����8�����m婭���i���U�"E�3Dj2��\�]&Q5�(j2��(j�������%���f`����R��xoC������N�Og�Սu��U�G�������c��N�r�
1k�zx�/)���r�f�!��hվ(Z�/���߈۹ʔK�& �l6�� b�    =/G�ON}8�v�
N�r���#s���r��W]���,�����r�f�~_-:�y=Xs�qo��+��%�m߆o5������J^:y�p�K+��
ę��u�g^���X��8��ќ5-  9    �Q_FJ��ua�YX��_Q���zM�6�����ٲx[y���N_G�/M�ٍpm�ܹpu0b��\r'v�NG��y�z�.-�3�8צ��'���gŘ�b��7?�rߑ��p1rD�(        L�pvΔ�ɖ@j�'��l%�g5�;![��b����{��_���l�}M|�W�+E�� zyt:^`������%�eLS�1���J��]���y�Kc���\Lf�       �����sm�fo"݆iŷm���D�<��/�g��|���<�����u.+clǍ��#��|�=����)�鷝����z��g��~��㸳���:���W�H�־M�Ʋy�}D�,�        �m_�ճu��Y��6ka�Kڒ�	,E�M��D���.�q����gAl�wU��!�\��C���]�1ƪ�JkVY���U鬈���        I�3��^�έe����e�#�*�6W#&�kՄ�)Z����-BJ���UYE�b�JR,�@��iZ2���'&$        �5l�]v�p�U�K�j�m�k:�}��lT�k60+�C&��m+��M�qzX����������&�Ь,�'
&&@        �,��Z^�ړm�Pd�jڢ�t:Ԛd���A1P�T�ɣ�j�-��IYZ�"�����H�B�!B�8�1         �ԷJ�T͵�4۬WY!��b�[%�]VXۦ�{*�Q�J.�e	�+c<��AY�a����4h�Й�b���M8�9��,��7ˍ�� � � � � � � �WU�i2�J��9�Ԗ�P��E�����y{��c;�͕�����ʗ��)�¶
hI�㱗~}����ɋ��0��wq8�ٹ� I $��T�Q$	$�@X�.�HH	 $�[K��v���y�ϗO*��~��:-f�O��~�^��x�W�8���Vn�ȍ!�nTy+5�*?8�W�����K��    �e��    �OD��J%�~㦼�苟:z �:z �;�����\����ݒ(\�

Qˀ�n=��qU��5�    Yue� �     �u��z��\�	�9�o��=��=���`��l1��l1�W2�el1��l�Uā��l��ʱ��.�� -       !01 "24A#5BDP��  '��r����������������th��S�i��7��rd�h�tZ� ڦ�(�tc�\.ւ�֒v�S"���,k��w�t�������Q��B7=�D�9�E,.c^�>�fE$�J�:�E~EPW��>� �`~ه�Lq���	�|NcM#��)��	=���O#?*W��k��5�^�%�����#X�d[BT6i�C�h��(�)RŊ~�E�Z`$qm��QJ�Ud���j+�d�P��z��W̤sY=LК~�Ri+:�Sml,v܏��B�/c���W^I��G\�S3�� v����g66����IN�f�{��E%#�)Y�ŖPF�Tq,_MEl�jȡ`�4��œ�q�l*�����2lͅT�9�|dG�Ы.嬈T�����7޲RXI�VC�?�/ӑ�;���'�����]2���D�|���9�E��,�_(N�(�1��ky �]?�97ۈ���>����'�g��<r?��	5o����鞛�Q+��_�ς?�l9�[Oj� �F�\��e���?џY�m�2��(!��bq��T��"���\�%�	:�s�������}[�R
�"�M����Z@�[~}��g�G�hD]z��қ�^������ke �>�:_a���c%Ak�N�d����n�-������g�"��VӦ����S��(�{ ��6BR��P�Β-�7�=�wJz=(۳+�9:�ߴ(�e#,,��1�� f�����&.1��"�:<�d�� ��3�:G:���cb5E��~@Z6i
;�����Y/wj^��j4>��V#����Y�9�NE��W�q��5?�m�[H�
�:"�g���	۩�S����յ>�֕9t�Ӵ�T��F�Om˙��f/��1ku�S�:������>�� � �f|������{���HG''ب��2��׆6UL�&��9�I��2�F��ǌ]N3�־U���L)a�^�V�CO�r�l�\��1鮅��}.Ԟ��U��������>�� �1����Z�8������I.E4�(�CEt�A����6z�]�N��6dC�[9Occ6��OӦ��~���B���<�:r���ɲ8��uu�P��f����v �
>���?��,����FG��M�M`*^4��\�YLb�����D$����
```

======================================================================
## 会话 293
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/10dc2441597f4bf1b0b22b9345d9b29520261204.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��             ��    ��Lhcb$�%��3��մ�+�d9���]RÇ��I��bbW2/Nr����YX���Vo�y������Q	D�@�(ȎI J,��.R��oc��,r�L`�]��Zp��Ζ�*;8�y��y6�r�f�v�a�ˏ�Zygؠ�-y8ts�c ���'�� � �Uu�#*U�4v��O���9v�3��!љ�{7SVP$�@%(�0�t2#^��.y�" d��4  CCq`�V�d� *��SL������=7O��ʬ���^tfS���:r�XU��rA�aH�$D�EM�CW�3�v�p���*�چ�   `�q	� #�J�	��d���r-��<����{6���O�Vn%����5�0   JA��EH"��F�=�Cw>}����O<tp�v�R��ҵET[��5�9,�7��
d]�І�qn��s�dn1˽ID��f�+��
���9gOT�3�� 4��0�Q��s��"���"uy��@�DaK���9j<�=�Y^��'I�).�_���̲s(&e����s�<[g���G������s�����/�<ϥ�~��p4�e�?�;��H�r���,v��rv9�E����x��{���ʖ�u�F�a��Ƽ�ج��i��$�䩖���9�՜�R��tb`7%	�#�9,��O��9�8t9z�7y��<����ۜ�G�w���)�a��xǥ��G�<�v���z8�����:#���L��y��#����0��FQ!��\�Q��=���{	F�B��PL�hi�u���W�f�����y쳳�gK%,=o��9T��`��Ѓf0��೫��S���"�YV�|�FJ� ����׳�-n7ؚdb�%ʴY@��i$�9E�Q`�ɑd�	Q��1�R� �&"@ !��!�7eLV��,랚�]D��(�b�b����/%�`� &�d�I�q�&�!� dT��@ 쩃,J�[��^�ٍ�ڑ�����ѬjY�r0 &1  ߷�d�^�?v5�������R��f��ԉFq� 4��YX �ͷ���:I�L�nCj<����h��i1
ɢ-� �`�L�u�ze�\˶㧘�%ה�	Q��	J%(Ȝ% $�%4E��ӔN���'��s&��t[\�t`a��۞zT��V��	0 � b�[T��N�[����=5g뢡(����-q�%(LLC#! 	Ē@�i]Դ�f{�T/�,9�e֒!n�F9�BQ�I�F	�&`� 赛R�,����GB��>���$� &봜�ujҷmD�11��	(t1$[P�"��θ��Q���H�qa b    �-�Jn�q�\N�ٿ��g��j��A-�d��%�W;�c�d	'X������U��$(�˦	���\Q�Y�7�T�)�v8���  � 5'Tg%Y*f]��k �����ܦ�"R��� %�5bap�#�!ss���~�z�ͻ����)EIBf�qR	�T&�at�騢7���-R`	���JjT�H�i���t�Jǡ�����CL����Z�L��N�%0ў��u�ī�����|�ki�F��P"]}W�eͻ�IZ��CC��� 0       !01@"2A#$345%BP��  �)*V�5RQ<,�1,u�����&���
\aT���S��u��{b��g4O�Ǖ��2�F��ܶ�T����#/�=���4��榴�Q��**ι�0uZ:%,��C����f��ޏ�0�ހ� �K+)7d�.I��k��}>�=��*K�j.)'�g��-w��P�4��n���`=�5�@�V�`�D�5��I�F{qџ�������;Q�;��sTS+Q�9)�UN�ֹ����3b��� �sIr¹��ӡ������&�X��v;��A:cX#��-sz5i��`[|�\F��[۬�kh�UM��A<��g��J���$�"*��b��g�RR�'��τ�h:	�=���{�|�,m�CV�5��t�9�ޟR�2֥�F�Aw
ȗ�K\�1��P--יmx� ���'�A�Ȼ|C���ڣ�E����kct��$���V�[�!��m�)bam$Q_f!-̶�ܥ�H"�-��Km��rk*����ch��|asAsX��|-+\0��ң5,5E�\�0�X�$�D�ɒ�W"Jh��E$�$Q���2�=X�)F�sD�-^���K���2�khqs:���	/�K�:��,��Ң���'?Ѵ�ݼ���L���)�]=�f��e�w�]�����}�U�c_�T6���Dq�Nct��I�b�+;s޽[�d*^g}�1N�^tc�J%JCI�㕖�a%0�T5:�E*��E��n]�5��?.�S���gKqb֎#rm��{����^��1�M�X7���^�\F��V�=g�>�c3[���4�F�ɤiq�GƂ���[I9���+<\�n,�4&xkR[��J�Nk�	:a�}C�53h�i�)X�
*�*�R�n9��$a�,ek����ĸ���ݱf��G<O�����EG�����:NN����{�hb���O��F�kH ���F�i�޶sd�-�@�I�/�w<RK�=M�1\��9�gqB����l�j|Yn9���+����Ⱥ;gM�S�[�:Sn�<afT���Ky/n�n)xa�����20�\|�p���緖
���*�
�mF89f2���P$U�r�ŕO;͠@xO�Գ\�8F�o�/tO���{�]�I���צ��4�gi���䞆�O��)�4ib����k�5ɠ����;M�q��8��v��	� >�i��U��t���NWZ��y�[iXX#G�-�q�+t1��ɾ����8O1+�"M-���Oo�ϼ
�\Y��d�1�/kw� M�}� �0�����$~
```

======================================================================
## 会话 294
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/d4c89dbc056146dda13309dcd4608d3a20261203.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��4ICC_PROFILE   $appl   mntrRGB XYZ � 
    9acspAPPL    vivo                  ��     �-appl��g�F�K�Dn�u�                               
desc   �   ecprt  d   #wtpt  �   rXYZ  �   gXYZ  �   bXYZ  �   rTRC  �    chad  �   ,bTRC  �    gTRC  �    desc       Display P3                                                                                  text    Copyright Apple Inc., 2015  XYZ       �Q    �XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (8    ȹpara        ff  �  P  �  	�sf32     B  ����&  �  ����������  �  �n�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((��  ��" ��              ��             ��    �.L=�>y'����x\��ڷ���ԯH4�3��$A	�i��J$����`$A����b�Ѝ�CQĴ�kXB���N��LJvC.�N�;VPJ�¸s֕;��,�]kuGc�kG44jW>:ȷ7�v��f��Z��oO6�[ ����ZɌ�+m�lY42<���6�215�
�,���Ҽ���ġ:EP�#hP�Y�s��Ρ�'z�xV��:��2��4�4�`<d�0@�laS����z��,u@��^��Ӿ��sk�.='U9}n ^͌�E���3���͍���)>��t�J�%	&I�-Z�kJy�����H��lLd�B�Kd#3��Q�z�[-t-�<�;U��z��$M,˓���&3�n��9�g�j�8��5's�UǤ��!*VZ$� D�^��l��K�>�o7X��b����
�6m6�H�"��C�'(�RS��K���^�����ǖ�-�X�7Uf:��k��`֨D����r�e	1⢦ w�^�?nNy�._BKmm�)�hE;*�$$�!�$�@U8�C&c�\؍4�li��B��$0���3T���	���.m\�O�㳮��OG�[�P�����)�L#>����9����D[H����	��f���r��r�^wL5C�\Jf:cX�e���C�{GZO�JR�Ѿp�v�^�jc44X:�"�j%�Y#��� �4)G��l���t
��U����F�4�_W���gLQIU�� �]+���O�����w�[AP:2��T�"�qRH�e,�SKI�CӠ΋��M&�nB�4�@�t�.�&A�$F�쵠{�H'�ءs=:&��})E�5waYp:���m+\/���r6�9^,��@4�&�y���ZY��k�70�i�8&82A:��)4.e=����I@I�`Y�c<�0�k<�U����-͋�,��J���y��'G��6�_/��w����͎^��!�M�G~n�zI��ԚN�x=������G��E0UB8�A46JQcST�uRYՅBHֽ�q=�q4��$�a~x�}�b�teŰ-s�6K���mj3�t�qgaK�]���\d���qv�ܮ��3ַ�>�W�Ս��kۖ5����˰��G���b+�a7��,�c(go����*�|,%8+�2w���Nk�����N��d�.@^�T����u���#�»��Oab�X�t��j旧Պ�gs-���J�^�7�ފ��SW��̼��N~:f:��T'9i� ,��r��ɫ4�'S�!eI�4�J%��6��8��ZIV�݁r�	���F���ڥ��nHб�&�[|U�u�����>�ӧ���y+z���V�|EPq�e��)�\� ��d��)��ԍ�O�s��{�Lgk
�2C6Ey����I�	�-N�j :A�teM���ݭ"呫��ڼ\�k@a3O4��>t��ä�7�N�(�g5��s����حsl�=�Z�d��$n�X9���	�vX�9^ƣ.����?[��*�g7N�ʙ��{%)�ܗ�g����q��.�a¯k`�s�� ��g��O�� ���z\��{�<.��ғ6����.d�m"�h��zY�����V�N�ɐ�
U9�N��� ;�ܜ^_BB�ө|�ڕCn�@���5.r���FW~j@G�t�k��x����7_	�O5�;��I��Z
$ X�	I�"�ak�6ޱ�����'?��u�x5�c��S8�펆�_>S��lj^�h��H����ߩ��m�Ar�"c�s4+Y�_P=q��*^/���� �$�Y �$����:@� t�;�Ӻ@���g�JI7��%i-3�]�����5�K���6��8�:4�̥K\H$�o뤧JIg�:Y�3$����tB�ى%O�� .      ! "1#032A@$4C��  ���L��K0��b8�wcD{7���u pDI��M��}v@�+h$� ���ȕYŭn�\��ߌ��� ��P��hְJ�"&�s�!1�1�eˮ��)�F�n�뮢o���D�i¹ʡ;����tQ8MC��oh�x��|ƁOr��[��&������]$����(�{!��0�Z4�Cێj������1�r������tY��kX.����X�*B<^��m;�VH�r��W㠟Tu18��b��7qx�vN�c7@&*!8͇X�� �ԏs�Nlg#��Z����W��ˆ��p�*Ǭ�:�jj��'n-sȞz�=�)�$	c�/����@"����zpq?���s��/�u����ۙ��E���Mt�z���1�{'r�Ms�l�.e�F]�����B
```

======================================================================
## 会话 295
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/684a491d256b4a01897583bc7d62339a20261204.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �6  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��               ��              ��    �]�^d��(�mn�R:8@�� �|��[���ћI[N0�u>NBz�c6�.�@U6���t��@����$�5�c�`�xL9��б�+F"S�0k��PL��Ә�oc�O�庣v�9W��تB�d��<�-y4n�ٍy���]S��Ǧgը���r�K\�59�L�f^�d���U�'I1$��@��8\�"�$-g`@	�bA&t@0� n%҅^��enG5��b�����0�^>�B�Gso�,�9��\vU+�"�n�5\�Jn�',�VI\���;�ΰ�hA�Q�� Jw��LȻ�q�,D$d�=콓���&v�Fݺ�}i%�/F��ܪ�Ϫ��s�˞j��N��2O3^��I)�N�\Y�9J��)���u:"��2��rL�M1	$�	E���jvw����CH�[=z�F�K�'�(YmJ��	��`t<�ޮD�^k*�'�v^�Cҷ'C2#E��l�s�Ⱥ�W;�S�T^J�LZ��Z�0��y�&�>���M.S�,� .ެ�/��
��!�z�g��'AbƠ�ǲ�����˲���m�Y�:)��P6�vtC4���v��d��E�
��WR}�~
%T�I�W���Y� Ft�V~m�tN�i��E[�I�!(�CBh�e=R��m�d��:�-�Sh�4e@]8��f�
��a0�L�J!^a��o*e*��p�e������)���s��Se�,��ĨP�� �h@$J+#{i�6�錧���W*�Y�9�uv4�	�#[Ku�O�b5����d�_E���a���w����� )TS4��RӦ�g�%��#CkA�G��Txw���r��ց�zə:pxc�	�}r��j/���*,����ŧ��	M�78�Q���x� ]��"�{+�@6�h�&t�f���`fE_E:Zª�Hz��F*�X��I'I���N9њR�f*�z�a�9���c����H2U�t8���hjU�(K4@],�Z�*�O����l��Խԓ���UAM��B�M�[k�����P&��8^�ru�[>�D�p'��SJ!f.�#ykm��I<0�w�]7��{<�ݻ������J�Rm؀���@��Y�I{P�m�Y,�n��t[D��VT���V�n�4�B��W
�.�n�6�K���7S�kdAX=�O#\N�%
/���n�Ȯ��~,ӳ�ػvR��j����K[%}s���V�0���h0i辦++_7IK��_s$����5�S�uY(X��o� ��4�A��㕣��:@�dRc͗=`�]7�~i�Qm*�w0:];L«`�f�IQը.)�T��#;z�WQ�4����f�g.-
$
V���W;��'{�;!��>4��;\�5�Qz�ET���s:��	;s��T��i�`����*Mwʖy�uWU ���ul>�@K�K:Z2��CpPM�jy&0��3�M������e�Wl�sN�kx"�U^ސ��/o&tfB�d�C9W�O��x6�}�	�V��;B�MCY���p��IͯR"d�3yrZ	m� ���5�ϔ�LDX}D�w�p���&�y�������� =�h�g���,�<9G���T��@ɼ*V,km4�¢H������zub�-�3N�����)Ш�)ά���T71���-��j�8r�WVQ�V�F�n���TȌ��՞[����4��f�q�L|��#�}w;c�Ί����KZ�J��-N�5g��u�Zt�$K��3�>�����G���T�zz�߹"���L*wPw��y�+k6ӌ�Nͱ�2g?6��6�z��L��:�u�ty�0�����/>���{�=�%��èЉ	��������O���9��c7Y���m hٺ
�١���G?H2��19^�C;��LL�^@�W�'1�֋������f`��rY�kۂ�����9�Zh&1� }f+L��f!��V�:T)-�x'KA�D����^h�ZV�������ͺ�[u<��T�am���y��ٜl;뵐!��˹�%2a�dvp��7.�9I���Z/��Q�U�F�ʅ�����i�M� wi	�3B���c��n��E�S|Bi^��Fy���.�0J�[c&kg�͚�����^@F�N�Ձ���JD�K34:�F�4�4�LI �w$$�I$5	�A�î6E:��TS�y4�,��H=Nwm54j������^~�j+6��,��f�r����|#���jNβ3:wzM�I��E�M���%D1��Y�c�T���i$�$�$�$��@�CL��"6�N/4&���A��49;VQ�1��`��'U7�Ү�J�݉�Y�8N��Y�c
```

======================================================================
## 会话 296
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20251117/a69220dd3efd4d3e8312719b6696fa2c20251117.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   �/�  &iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop 24.0 (Windows)" xmpMM:InstanceID="xmp.iid:D998E6D4C36311F0B2AAD8EEC811FE61" xmpMM:DocumentID="xmp.did:D998E6D5C36311F0B2AAD8EEC811FE61"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:D998E6D2C36311F0B2AAD8EEC811FE61" stRef:documentID="xmp.did:D998E6D3C36311F0B2AAD8EEC811FE61"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>þ��   tEXtSoftware Adobe ImageReadyq�e<   �PLTEGpL\:9N"���* &���UKM5+-, [Y[mik���������:?B#$$)**:;<./0������457��붹�LOQDGI⼹����������8:\`c��Ƴ��hkoqsxTWY���y{~�����⍎���������׮}x�&,篪&_���Ѵ�Ǥ�;���㑍sUR�ih�UY�r:�   tRNS ��Kd��@���HΏ�    IDATx�윋n����9I���*Hh����.308NϾ����,;�7������|��Ç>|���Ç>|���Ç>|���Ç>|����Ϗ//�7�=\(v��Gx��y�m�_ ����FY�=FYVq�ײ�c������������8�9kDFD��<�N�p@���?z��Ƹ��]�,��"m]���z�^�z��'�xk=J��T�o��mO������V� +��S'�����'��朶Kzԏ�Jj������D/���_���w{V8����#��	xt� ��y<n����;(�_<�_2�Z����V���ȥ����8����۶��O���3�R���m����)a��P�Q�%-?`�*����k����Nu����$r��9f��h��5�5xm!V����Hv�.n��/�i�5xx�d�����»|��M���Q;Aԉ��(;���/ìZ9��Z�_�̻�����X�ېSS`�ES[���,�@-8�3��C�\��g�|*���k}_{��d鶰~�+�ݑv�l���Rá6Y��F�D�Wwõ[8�u��Z�n���}�C�ى���:2q�v��Uம]��Ӧ��Q�#%�HL��:��T�C�}��#M����Oy㉒��g�q#�o*o���o�]��gW�q4��RN���yPݣ�_����?�c|��?�֫v��*�l��,������}��7��H�������wXʡ�_>�y����L��؏V��\��:j5N:ۚ�&�Ӄb��J�b�����O��#y�жq�w� F�>��X�}lU~4̏U;l��<)�ʐ6�7����ܰ+n֐:d��Oͬ�x3�9�����a�?����!�}�?��{6?��x�]�yA���^i6u0x���ns��mP�A��sB>�.�5��gm7�A~���r��&���@���p�����@q�*�	#aQy���[��)�j�:|H��u��(��F�#*�y�mڭ�/��_�=�R���ȸ�xU���nȟ�\���
�)�Z5.ܣ� ,�I��ؘ��;�A��p��3Y>y��y~4B7��DZ�����/J�<.�o��&u2]h�����2u�	+7'� �s�4�_�_���?���G1U�����Y{��$�*>yP��-��	vYm:9��HU_��x����v̸�#����O�I��-K��;ɼ�Y���|N1���L�@շ���=���Trj��v� v*�Q��2rm����r����?��Adzň�`h��|q,./<��/{B���PO����W���<�t*6c�U� i���kK�D�"pI�m�g�� �@P�Qzħl�=a��N��է�����#?)��ٲ��ꦱOI�CW4�����Z�<[�������q�̗�m�g��an���|�ʝ'�7ڴ�T��s���{ė".��(c����y�(f\#�ε��q��%k��s�], ���8���;�]���U������!9CO���r�dGr?�v���G;/���I�<��wmY�7�׫yM��&�r��C.���un���%�
��I��q|�[��]�I�d�|���Z� �YVe)U�����r)޺���5,h5�Y�ᬳ\��Ā��ñ�b����ku�s�סJ�ȃrz8���U|�Z�r)�!�:+�ƂN�ݐŅ�}�J|����)EA+E(��o��B=>�^�y�P��̃�Jw�����j�`��'mZL���)�����m9/y4��6�i{X������!�Y�^��S��=�!��[��ؼj�p������I�Zؚ:5��-T�H}�vdn�Z�/��&�g<W�-����������誽���(�W����e�6�nD� �7�?�ǰY�>kø���6�.�͓e>C�e��T��������=��^�K����:V�'���?�\��`S���
```

======================================================================
## 会话 297
**请求**:
```
POST https://api.kurobbs.com/forum/like HTTP/1.1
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
Content-Length: 137
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=12&gameId=3&likeType=1&operateType=1&postCommentId=0&postCommentReplyId=0&postId=1580644545409810432&postType=1&toUserId=10525366
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "b614002b-cbbd-44db-874f-0e09dfa66f8a"
}
```

======================================================================
## 会话 298
**请求**:
```
POST https://api.kurobbs.com/forum/like HTTP/1.1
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
Content-Length: 137
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=12&gameId=3&likeType=1&operateType=1&postCommentId=0&postCommentReplyId=0&postId=1580499787389554688&postType=1&toUserId=15348053
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "87581889-60e9-4371-be39-ac2a80494eca"
}
```

======================================================================
## 会话 299
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/8105a1fc7f774595bb1f3357605eb33d20261203.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �6  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��             ��            ��    ���ط}F���D���t�{�Zv�e�ZY%��ۗ%�d�+/�	�|'
B\@B��ԭu��Jdݤ�$`<��_�.�%��8��%�R[�e�Yhg�!%��ʇ��V���N�Z�!���-˜��KK�"RֵW����Z����r��CU�y�䔠�NP%�d��[�C���H^�8R�����W�L1�7"yb��>>�
Ό@c]8�;[~>Z@����Kw��v�f��}<�t�@�����~P�����gm����_{�"R%ӓ4?sV�����E	��/�	U������8�r5�e�}��5~�yy��;^��.
�%���\�2�"��(+�S>?)+=TN;�N9���=uv�|��>�'��1�4\��O�>�[�5���@Cp_�qV�� ��s�_~R(%sߒL�39X� v!j���Jz�N�����.0Uʒݵ���R�s �S
�	�l�NZS��m�6� <���P*O'��/&�|����K߁j�eR��R�V�TU�~�^%G���=+q��#�2vk���nƇs�u�ڭ�Ҧ�R�)�.�c��!"�#���Dl��yӾMks�7��d*n�e�?��u='>�i���O"Ϣ���D�-UOE^��UH��)}AU�ΩQ�ʜf�#�<d�K���Z>6�^f�7Ά�B��Jɮ� �&o�C4��Y���o�׋��t�"���r��쐿��y���c�Xt�q~��}f<��p.�6/Y���\�m��٫��z���p|ڧ^+Rj;Ԭ�<l�s��yP���}=ϟǆ���jw2�ƺz��+f��ɩ��EF�Q�����ߦO8�5`��4w��q�^�^c<��/9�����TY��7F��E�#?�K���3L��ש�(e�0;���UV�&o%v#;�I�Zi���\��yKw�;xr��^ܵ�*�0c�vU2:�'�:#Mf�:!c��?3}w��W�
Za����z�:]꛿��XםeV3�ԑ0��< .�6�XK�e�t\����T�aΔ���{$��hVl�/���Hm5�YCx&ه�p����7�Ŀ���E��K��hm���S[�Z���X���
���/��Y���Br�W|����-�������&����}�hO+�2��oG��\ė+��ilu��0�{J��*}5[�)�s���'�e]���l�)�p/��lB��s5��]\Ѱ�kEmko�2�~2(u�A���2v�|����_Ni���vIg�Ϻ]`�!�"��zQеQT�Vɡ�1��푺UWry.�IX)�'+xY"��*E?l��F��i�3�M3ر�3�M3N?t���+���\{��5�b��:r ��.[�ص�<{����?q�٩w5r�o.��;q�Z�Mdz���m�WN�I�״��oO5'cXt�d��)S�}$'y���e!�q��A�,��ae��$M̃m�5}�b���%,�>g�MxY�9�x���k>Q�G��y��W����3��fG���T��i�oK��S�e}%s��Nz��չ�֚���9���=�/wV%:��;��N߇98ZԹ,;�:Z�(K��f �\�=�qV��::�q�s��x5cSSʟ=5̦�:�5��y�5���������z����8Ǎ7����S+j�{8L�W�(������O������󤴌�� ���lKs�,+ �Z�*�r��v5�4����{�n6-A�yv�a��`�4�7e=���rJ=b?�I}B��Ι�AњSPL\�7<;@o���v����6>���a!���W�^l����{o�z#���y��}>1��\>M>�����	P�	��lh�4�,\�@Y�o2��L�9���6��"���4m\{)ua��Io�S؏:�m����Mg���s˛b����N�mO\���fo�C���� ا_ !%�ji~ݷ������]}�</O��/�]>���p�"
�,�{��f�Un�X��缵T�;�%����sZ�KGU�����W�x�5�������_-��^�ǰ{^`�o��M��:}?L���M~�h_~>���+i�����w�����Ҳ)K"[�Y~�v�'{ S����\X���F�%�T�]�3��I�lZN��`*�1��kȫ�K$�����93޵���'���'���!+'���I���� ,      ! "12AB0@#$34��  � 0� Z�6�k����ex�QQ�����Q�m�Y����zW�����)Xe���)�Ø[dM����z����u�ae�U��x:z�U�Ի�� 1���#S�F�<�eG��,�u���k�5�Ϭ�6l��
```

======================================================================
## 会话 300
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/6f0efea8aa514f81b744792f3e498a5a20261203.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �6  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��              ��    �3Q�|-4@��>�x2tƁRLIH-�����t߲ժ���A�w���Q�q���n��y�vM�s��=/=�頋�E��$�2H�2O7T:�Je:pI;J�-�kU���ts�0�S�[(�bi��4'��d�&vk5'm:`�҈$���g@�*��u�sZ�4�jT�:^�9��گm��̪̍�r�����#�q3:I�� ��2���<^bI�<�&�O3L�(|m�c�IF�rv����j2dS��؝�Iى:��be��3���uέ��[ԱR6��ew���PÓ[�|�QVk�Z�eͰ���3�߼�w�$�gI�2kG;T:��0�1�A-|���	��:��;��gi�\2`O1:A���t8�U`๮&<Z4,i�e���O4�%*9X0�u�x��ˬ��,ꗡ��J��ʇ3��Y�$�4�D����E(�/(H$��=���P	�Aų>�:��Nɒ����� �gvp�dʀ�Y�_#�����iۯy�^�L��6"F2C0�Q˩����y�;�X�@�yei��-m��y.�Z����q��5��۝�@�$��w�(IL�7a&9
]=��J�iAŨs�N�Ӱd��	$�J.gf�3��W^�N�@攢IM�Z�K�`���iX��q;
 ,V��{9Y�e����6>��.�������M��j���Y���{�^?b�ʄ'����-�Jf�R�\'�s�
th_��(˲�S(ӱi4�T��� ��@��'5��pS���[N�P�;����I�gSCJY{43y��k;�L�n�`��m��S:���t|��鞃��p!�w��<�J(�#�mQ���s�$�����I��\�e:vi�1����BR��d%���ېG�B������|ݶ��:R���P����rQ����Դ(`A�,(	$��vZ[�~w����0��.w����S�jSDw16`���ͧ�A��rI�Ӳx��d�t�4�d�ԙ��-�`�ml��{}73��ڛ�;��wI��#I��	Ν����,�Ƿ����<��x�A4�`C󶿗��5��Bpb�9~�+�gS"�r�<��s��S��y��N�.E2ZvL�!�PI� OI1$�:��X�6ڹ�2���bt�^����v`��9X��.�_?Ej�y�t4�^ON�����spQ|[��k+����|x>×�]	�l߫��4���(ɀ�4����o��(ƵWKC�I+���,x�I��V��FG{���{�p��r�\CKG��g~��Ĵ�V�$��/k?
���!�X��y�j����dur/'{Cw
�J�sY������	��Ӕ!(ܮǎ�,����`�ĂzU��_o�Q����g�/���a�PI��6�		�'v�ñ��ctԘq�N���4����ٖ���^>�����IeoBԱ�lR3��Q���3�(�;\Ε���^Qn��~<�?e���.�nӌ�R*sSL���1iEDxNユ-��8���Y�Ĕ"a�M��G�H��Y�sދ����2�����n�3O2dG`MV����rӭd�p3���a�	�(od���n�<�ܣs�Kɻq���]�a���<���&v�(�z�u*/k�[I���y�d맋Fa�Dn��6�jjs��G�ʘ{Uo!��qݧ�����/?GQ]Zy����Mj�b0�Y	�&�i�h�ΧBX���AV��]�&�Y���L�~̲Y.�d�K��;hX)�A�n��ЎP@�N냱t�[���U]^/&fnJ�p��į4�'a�2t��۬N}�m��#W<��L�L���ژ*��!ԪԷ�X��(f(ϭ�j+�(�9�<�/,�<�m���K���D������=�{a�Np�+X���Og�h��a���*7�쥢���Hd�@I�@VL+�����L��Q��
9�~�z��d ��@����QUtPމ���̌����K����{Un%���S�ݍ(M�E$���A
~��~�U�#��Ͱ��<��0db-]���t�fo�I^[�vSJ!�H;I�	H��:���:����OZ��&<�T��C�QZ3�:���V�?7�:�e۱V�3�bFo��7�tDk��� ?A��(������^�pӧ:�,z;A�.}�*��)�\BJ��^
TT�*�&+lX��L@h�iW���f蝱+�cS��9N*�}l���|�BM45��+++_=:�E(�W�Z�餦�)�g\�պ6�xJ>��G3���(������qӧ0�t˺٘t�>I�yvoZ��e�$��:�-��4��6#0q$@jqNN6E`.zFM�FR=���G���7�N���� ٫��>���P�EJH�+o%j��y^Bң{L�P���Ԗ˜��3�u�q���_�
```

======================================================================
## 会话 301
**请求**:
```
POST https://api.kurobbs.com/forum/list HTTP/1.1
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
Content-Length: 95
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=9&gameId=3&pageIndex=2&pageSize=20&searchType=3&timeType=0&topicId=0&needToolCard=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "group": "recommend_b01b",
    "hasNext": 1,
    "postList": [
      {
        "browseCount": "5554",
        "commentCount": 99,
        "createTimestamp": "1797057346000",
        "gameForumId": 17,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 2,
        "identifyNames": "coser",
        "imgContent": [
          {
            "imgHeight": 2880,
            "imgWidth": 2160,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/63538e144b044c0994a870ca847e05a820261212.jpg"
          },
          {
            "imgHeight": 1920,
            "imgWidth": 1440,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/8b2b4419832f434ca23be3f105b9105d20261212.jpg"
          },
          {
            "imgHeight": 1920,
            "imgWidth": 1440,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/5f868a39289044028327be47ebe37b9d20261212.jpg"
          }
        ],
        "imgCount": 3,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 2713,
        "newIdentifyNames": [
          "coser"
        ],
        "postContent": "",
        "postId": "1581318653679865856",
        "postTitle": "【安娜cos】4.0了漂泊者一定会抽我的吧！",
        "postType": 1,
        "reviewStatus": 1,
        "showTime": "12-12",
        "topicList": [
          {
            "postId": "1581318653679865856",
            "topicId": 452,
            "topicName": "归于暮乡的旧痂"
          },
          {
            "postId": "1581318653679865856",
            "topicId": 90,
            "topicName": "Cosplay"
          },
          {
            "postId": "1581318653679865856",
            "topicId": 445,
            "topicName": "安娜"
          }
        ],
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261102/6483c48a181649e793e5309cbc51c<REDACTED_PHONE>.png",
        "userId": "30**23",
        "userLevel": 0,
        "userName": "小**钳"
      },
      {
        "browseCount": "2862",
        "commentCount": 8,
        "createTimestamp": "1796994641000",
        "gameForumId": 12,
        "gameId": 3,
        "gameName": "鸣潮",
        "imgContent": [
          {
            "imgHeight": 1403,
            "imgWidth": 2559,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/9cc66fe780c146ecbdb4e33832526e4a20261211.jpg"
          },
          {
            "imgHeight": 2177,
            "imgWidth": 1272,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/04bbbb7dca654d26bc411570c9ba0efe20261211.jpg"
          },
          {
            "imgHeight": 1199,
            "imgWidth": 1272,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/5bce79870fa64c2db438622ec4953c8d20261211.jpg"
          },
          {
            "imgHeight": 1206,
            "imgWidth": 1272,
            "url": "https://prod-al
```

======================================================================
## 会话 302
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/a641ba036e9646bdb83ccae76092434720261203.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 



#%$""!&+7/&)4)!"0A149;>>>%.DIC<H7=>;�� C
;("(;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;��  ��" ��              ��            ��    �y�y+1��@�NQ������T��&�E
*�]ݗtz���aK0+��\ʴV���۝k`�-�,�\I"I"��{y�T5��:�<�t��*�s��Lѱ(v6F��:s�^G=Yo�y�y�.�w2U�S�طC:zUte`ݕv@��1��F�SM�=F��P�m�>��\���6�Zt��E��[2j��%� ū3����*떭�y�w�_C3q�K���çzy�c(� w�;���9���0��eVYj]�5r��
���(qe�l,eZ�cg���"�ުgW.��h�Ϧ��llr[s�+����r�Y�Yo%ܻ��3gr�NuK�Z�:�3Li�r��o^k��O%�􏐾:��3n��`�l+�
*�U�K�ʊ�Ĭ3�i�ܛ���gs��Lml�։����ծt�'�4�6�8�k��^ڲ��ơ�Uv ��"C��~~U�q���7�-^�MC)pd\S�aP����,��.�塘���2�Ŷ䘼v]��S<�ٚ^�?���nN�?I�͟���a.VŜf��v��G[��XK����Ϸb�a�|���ߟ���	�es�0UJ���R������8/Q��6^d��]�@���B��[��3����ju�����y�pnF:h��3�3�CO���&,0��1�������s����p�K懨�[I/P@�$��%4*$�:�^U�p��!U��0�:ֳ�ےS%Y�C@�Qi;!|2y���.�ּ3��z!�~s`k��Q�=u�c�����ؐ�RJ"VX]��O[��:������� ����%|��$=�j�,T�Wue�\	BJ�Y⑍�f�Ʈ�q&Md���}�bѫ���[�\W,���t��,�yvCJ�T)�E,�����M��� ,ת �͡��sNt�xӦk�mͰ�9�]K�K������!�H��̗[���NUd��	�$s�Vk�g�!��8|��:��Wd���4ݤ]ח�SS�:��4����n��u羘5�J��Ơ�ΥAY*��4*��6�����<�s��lل�\�"J
�~N�|�c��-u���v5�d��n�֮�i0�UN��hٛ4zN��Ѽ�^��9�}Po�˚(4qd8��;x��D	�v B�R.GΓD2ٳTa^�� V݃wiZ1�Yg7�R7?��oAٮj�u9�s����+\�&�L�f�As�v:y�j����T$�.���(��=:9�)b�
**��:g>p��u�2��Ϥ������Dy���Y��2���g��ߜ,&�Nb*�'�Mk�c°�{��;�&b�U�%G�9J��R��`�����=,�,={�x�"��eI|�S�Ŭ�g��f��}S�x��x��8|�?X�����0�7�V^��t��/Y�.����@=b��8���δQN�rv��Kl)(#���ޜя��٤���9|�����:U7'�����a��/WL�2k^]�=$����5#��������y�a�x	ud�%�]T*��.Pm�6t�����Xwt�����t���xo�m��ټ��B�2n;9���uy���Nc�&�<�Jܛr�cc�d���Oq�-T�U!*BI��$��!.BI�,pȉ��%��jt{�z~Sd����s��u���˒^��7�����:7I&�ɉ�RnYH����t�I�� -      ! "10#2A3@B$4C��  KHdf������~@:���W0}}LA[N�N��PM���S���w6�	���y�}/�+PI�Q6�p,������I"���n=��:�ۘ�M�Ci3�uǴD�_S<�b���kX���1~O@"�N9i譍��P�_n�v@� ؄��}���R`@ e�}��x��{�^�p��fM}�����.m�c,GF��A)�sUT,Z�9�m�͌���b*�2��݆0q��5���vl{���f�$��?�D�P�e��_ t_���V����l���v����<�M���=*)��C��Jw��m�)�/%�z�c�l&�n�#� ��_�,YpRf?��Y�:5�0|C6"	m��tT�M��m6��aa����L�ż�I| ��s6��#��Zִ�N��Wk3�o������b˯��d�f�>�tS�33=L_g԰��߷�EE���~f����|�����j�����ϴ�'��[h�h������� ���B1��LA�w_gvs���3=��<O��ǰu-���k��%9J����jֵO@�K�.�g���3_�8��Wo��G�����>�>�>�>3��<Aa��ό�<~A��ƫc��m5�g��:'�e����PK�zv՗��ɝ�TUIf�Ƹf�=�+�Yq�	f���b`���0f��3`����p�m�62�Q�l��z��i�]�� �G+�����/���A��"����:񝫻�'�,���'���ej��c�/3f3=T �Ef��)f �o/�z�9�)~�Ŗ�=��}��p�cM}�f��<F�]<Fcz�Qw�II��&YhTS\d�ǑS-l�6<����'0��|cؼƮ3�l�D괒�[#�MZŧ3Fݗ^���4n�����;J��sƠ����͗��|a�������`̕�j=�_�~C������k
���>�68Íi�y�p��� ����� �o٫�\_�=_�r������AX��������k}�֬�+���=�TʗivUC~:�l��ȮW�?&}v8�A3�~��l��e6r�궕Vb�\��lX`v�+�+���rDA[�76Uק�M�!e
�r� m�(�r;o`�ҕa��~Na�
X��̵�ޙ�􏇫�ډ�����MD����	���\M`��X(��iU.�[8�q�*K�`5�ȷz�|�VkX�����`@�_��~���ͺ�GQf��<�/��33i��m3333
```

======================================================================
## 会话 303
**请求**:
```
POST https://api.kurobbs.com/forum/like HTTP/1.1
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
Content-Length: 137
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=12&gameId=3&likeType=1&operateType=1&postCommentId=0&postCommentReplyId=0&postId=1580318199653552128&postType=1&toUserId=18826337
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "4e0bddf6-11cd-497b-8c2a-1ba6f6271ad4"
}
```

======================================================================
## 会话 304
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581106967995846656&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "5167",
      "collectionCount": 273,
      "commentCount": 27,
      "createTimestamp": "1797006876000",
      "gameForumId": 11,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 2,
        "forumType": 1,
        "forumUiType": 3,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/tongren-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/tongren.svg",
        "h5Sort": 3,
        "id": 11,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "同人",
        "rangeDay": 7,
        "sort": 6
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20251204/d849c1ccc93746a48822bf64d4b547a020251204.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20250902/48739be0f35544c09eee98b357b8b92820250902.png",
      "id": "1581106967995846656",
      "identifyClassify": 2,
      "identifyNames": "同人画师",
      "ipRegion": "四川",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "地点未知",
      "likeCount": 3336,
      "newIdentifyNames": [
        "同人画师"
      ],
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "这次放了三只",
              "target": "",
              "type": 1
            }
          ],
          "content": "这次放了三只",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 2,
          "imgHeight": 4678,
          "imgWidth": 2480,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg"
        },
        {
          "children": [],
          "content": "",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        }
      ],
      "postDraftId": "PaefIxcupSUCr8Lp4tRkSZCBcuUuVTOG_1797006845968",
      "postNewH5Content": "<p>这次放了三只</p>\n<div class=\"w-e_img-card\" data-module-name=\"img-card\" has-delete=\"true\" contenteditable=\"false\"><img class=\"k-img w_e_network_image\" src=\"https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg\" width=\"2480\" height=\"4678\" img-des=\"2480,4678,https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg\"></div>\n<p>&nbsp;</p>",
      
```

======================================================================
## 会话 305
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20250902/48739be0f35544c09eee98b357b8b92820250902.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR         \r�f   	pHYs    $�}  ��IDATx��wx�������S�Ž���t��@��fR?$��$�� 	5�$$���`�1���m���ew��cO��m0Ʋ�}���������ͻ��!�$M�4�&Jw M�4�GZ �Is� i�ä@�4�0i�&�1LZ �Is� i�ä@�4�0i�&�1LZ �Is� i�ä@�4�0i�&�1LZ �Is� i�ä@�4�0i�&�1LZ �Is� i�ä@�4�0i�&�1LZ �Is� i�ä@�4�0i�&�1LZ �Is���;~�.��Ȣd !���_{t"���r��& ��;��5��~�]�b@����������V]��`�>�~	�C�_���t�HC����.2�M ȏ(�ǣU�h@0 ��L�J���+p}�f,!Жz�;���6��f�M�_�G����&?Ecr3Ȱk��:�6t�O�
��U�ܣϯ���G���ÿ��(i�3�V]�L��S�N:�Ϻ5�M%�n}���M�L@]����M��AG<�y��G�g+�X�z���0<�˟N��Ҝ�$t"���K���6#�z���)}~�Zu�
L�`	�&`�>�j�ݜ��Xˀ�
D˫��z������#�� 8�Ѫkʀ9�`0���BP�sQ��2�EE���%'9.�N;9N.M=��R�M�K�K�M�#e[W�m�����1����+3\�y���6F���҅����
n�1���7�P�����~���f}~��@�&- � ��pp:��y������2����/�r3���} �;� !��	Ĥ� B�I����)M��$S�|��|�}��R�-eeK�UmAִy~[���ӆ���!Wn���B0̞��������M��l�fN,������eR��#�Ǹ�6���a.�V]3+-=�" �͜�7������/��`��T�+n_�2�88c��J�N�d3��Ϭ�,��e�
�WM��v]�StI�=�t�
���N�x�6���p����]�A�a2������E����"(Um؅�_�Ls�		4��&#m����2��ts��B 
��
ݠj@> �K�1�����?|�����o��gM�Y(�`SA���	����囸��U 5Zu�X}~��C�-,�����3HZ�n_��\���}ܮ*�*�ⴊ<N��ct�����*�u�I��I�������0������l6Lnhi lB��4$	)q�OQ�&M���/?��cQ4�O�[�(
>E��4�@�vK�&��:ǹ|��]BD�o��>a���%UN��h���粃a"��#���\0}�Bƪ��5oaԵ��C�=1q(_=���!~�l[&���};2*�@��ϪK�1' �4��m��
BJ�>��}���V� \�n?b��pjE�R�����{��m���u��X�t�&�H$��B�����E�:�jnd��A\���u�B M��I�4����{ٹ,�E����vEaU<�KQ�H@��V�`��ý��؅��uu4:C�6�&���h&	�$iJl���� Ady1�{�ہ�ڄ�`��s�"��$�}/��lA9ߞ4�?,ߎ)��Zu͕��*�￭�C��C�BD���y��C�1( $IMC�4l�d���׭�7`=�P��Ĳ.^�9�t�~�&TL�]��5�������I"$�(�@�	x9b���s�hKM�N�`����D����؅ `��	s�����9��rg{+AӤXӈKI�CJ����R8����b�k��y#f��C���U~?��nBiF�� ��>�\����(�`0�}�	^d��L��B�P0�ـ8n4�Y^*3\l튀�Ź�Ͼ�BZO3���z�+|�Ǡ  SU�:��>����V���2�(�8�zT)W�*�2�w[�����ƿÂ
��[s�x)�ֶ<B��(�L��
P�&C�����F��I�f#.%	$nE� @�ap�����9,�G�����)�UUt &%N������;�=����zގE�W5rU���~rv����ˣ6`eK�r�Q��ܗ �aM�nL���^g��nb��lI����(���Ǡ  PL��Î�nÖ�1�C�~�}��1�M�经�-�a��J������;k�6�M:�e(�	3����<^���Sg;�{��X��Ua��E25!E#�i6��-��0�����%��N� KU-�M6!X������g�^,�/�[h�3�n���)T5��$SQp
�Z=I�4�kQ16!�B}ͺ���L"��{99{L~�ee��e��j嬁�(�K1Vm?�{)Js�>�cI��݇��4{qL
 !%��u:�'�n���Vn!���)��������sނ���I7[��	��و3�����<^���UG+~E%&M�S��m�lO&�II�a���ܙW@��scK1)�!؞L �lS���i���� n��cA4;�1�؄`Gj��(&i�-iiE)y���|����8��v���99�i{�t����m�����������A?�%�2w, �XW�a	�V�B�уj0�^� @1�!�n_�2��
,K�գJ��Ƀ)�Yj�����}!�z�d�C�@���8!��4��d��Z4ğ:��*
6!X���r��BUcs2A��3���y����LBJrT��������f�L0Ԧp]�����=�7��LtBH)�I(��  I\*�(��H���V��*-��������?`\A3JKy����v�rRy.��a���~����Q�Fܱ�gɟ�[�����>��O�p�=8f��SQz<dwvԎ���V��2P�)�/�(�S����I�l3��6`��mB�I��&gy|�0'��!��h���:=I��ĭ(H��#,���0mw�B�L�o65p���@M�$�`MR�JJU��a7�(0}��I�w������]� Cu��v`Q��T�)�d/�UV�vm-����I幈��	�2i0ʴ��Rr��+i�&8�$���s�-ԇc� �h�5O 7��6~���� `�
```

======================================================================
## 会话 306
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "64b909cd-003f-48e0-a732-8081780e642a"
}
```

======================================================================
## 会话 307
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryAll HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "creatTime": "2026-12-07T11:08:40",
      "emojiList": [
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/7d663751529046938754c883ce05846920261207.png",
          "imgSize": "34605",
          "name": "脚冷",
          "packageId": "1796612919905790",
          "index": 1,
          "id": "1796612919911629"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/0f7fe2a2b78e493d8780891246d5577b20261207.png",
          "imgSize": "35616",
          "name": "生病",
          "packageId": "1796612919905790",
          "index": 2,
          "id": "1796612919921255"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/67553b88bc2f47a8b5ff6708493ae61b20261207.png",
          "imgSize": "39821",
          "name": "好冷",
          "packageId": "1796612919905790",
          "index": 3,
          "id": "1796612919930628"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/5d4ac25abcea494c9309ea8565fa3c9520261207.png",
          "imgSize": "40803",
          "name": "好冷啊",
          "packageId": "1796612919905790",
          "index": 4,
          "id": "1796612919939778"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/b4d129c2f47044abbf9e70e26b36e29720261207.png",
          "imgSize": "38565",
          "name": "风好大",
          "packageId": "1796612919905790",
          "index": 5,
          "id": "1796612919948935"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/62d6a966868c4e64b8049f5d6066fc6920261207.png",
          "imgSize": "45995",
          "name": "不想出门",
          "packageId": "1796612919905790",
          "index": 6,
          "id": "1796612919957910"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/72b7a1595eab4213be5dfbb1360987e320261207.png",
          "imgSize": "38983",
          "name": "热乎",
          "packageId": "1796612919905790",
          "index": 7,
          "id": "1796612919966470"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/360f678311cf4632aecf0abb7bab9d7920261207.png",
          "imgSize": "45401",
          "name": "晚安",
          "packageId": "1796612919905790",
          "index": 8,
          "id": "1796612919975425"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/9f077a0567f440af8af74b03959e717620261207.png",
          "imgSize": "46644",
          "name": "加速",
          "packageId": "1796612919905790",
          "index": 9,
          "id": "1796612919984073"
        },
        {
          "imgUrl": "https://prod-alicdn-community.kurobbs.com/product/emoji/0e60be84ff66443b8685152d2d94993b20261207.png",
          "imgSize": "47626",
          "name": "疑惑",
          "packageI
```

======================================================================
## 会话 308
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �8" ��              ��             ��    �\G�榪�Y��Z�%��� �� Ih � pcC�-��Pf׺L�8�SXYrK6FUX�XG���#v5đ��I�{m�[;��R(RF�Oc�%�X���+D8 $�@(E& @\��$�if��ט�#���Ӟ�^��u�r�s�c_H$I���wo�ȩ�x��qY�W��4ݟCm�iF�Z܊�_>�a{X�:ޡ�1�/7�^oܬ�����+NAP<͵��\�bx� ��+ex��^�g�\d��$�Qi �� �	� �@�Q�ޞ���1{LA�&2�H�J�1�e4�(k�a��'20����dM\I�#A �.abA ��$r�ic�	�ID)	�oa����&s��N��ғ�'���-aֻx�	��hi�$F.�����hi��]]�����P���=4��w�xN�M\CՆ�ETx/EOo8�[���s_�h@�&�><A����\} ��񐴙��4�� ,�խ�R�2&�k_Q��y���*�HElA@!1$���d�P(���GZ�CPBTBI�ZE ( {\�!"��%.t�}�	��A�I �] -��#��F����$u��H)�\���&�DѴ
=!v����y=��f��<�����ǫ�=??쵤9�`Zb��ԀV��մ�7'1a%�� "�kǒ���Dۉ���U!u��|�#.hӃB��qWaFhgNK4�� ��V��9��(s$Nc�� �|n����S�S��#U�'W����P��+ƒCD!$@$�"%�۴���IRI H�A r ��P��I �{�4�c��H�v��sXSI$������y�W������Z觪ڇ�x��vz9�~�>��H��;��h������:�4Qje� !�%b�%$��򇥇Bh�HHHHHZ�5�v��q�cx�ᣲ���S��(
ôd�t�L�|��%`�$�$�b��P�T��*�D�� R��I�b1�t�J"�E k�� ��MB4�l;s�D+�`6``x��5�XOrk�XO`$Z���ܞ_Py�����i�R]���L|�n�6;�I�o1*5N���U+�4z�)H�Ni��B-a@�$��Ԗ:�@$$@��$�@%#҈�ʺ�.3h%�D�S��%�D� q�Q)���Xՠ����1F�+�B:�U8Ɠ-(@( DH��������Cf֓�ti�m�+�DQO6ZR�S�m�]T�l vC%��NE�F8:z�;��0I��eϛ������C���n���N�c�rz|k~?���)Pe��H�H`,��{Pi=�MC���@� �� R!IO ���E)-��X��'�D�bI9�mdQ��Z�A��T2Ec=߫������;xp���9�9'Ɛ�  
HNcL��ֹ�D�G�8Uh�]K4�(ŬM\�E�4�BMN��b뫳�T�)�2*`үQE9��\�!�9�*Xtѫ&s��~�����s����|��z�B�~��?���)P���t�֮=^�?�z*�"�P4�(� E��<�$�$�$�$�ph=��Nh'�d��d�!vׄ%�B�.C�$K�	�B�Ь��J�tW�������rt[���c���~�W6N��,:h��!��V�D)!J�� 6C%�9�(�#C="]�h�&��'�5�j@HZ��k��8�fW
/�$h��z>�r��~��yy��E��3/��Rrz�7>�����J�iPd;u'�qk�c��l�'ս�%`y��y�wA��I�1욀h�AE�<��a���%)�#t�
��tS�nc�A�	$ �Up�j˒rA�o@�C:-�MI�)9��p),T����-�R�+�އ���t�8��tm)=u
��談c��b�(6�\�M��`�ld(�fAm#v�F�L�R*�5�V��nA�]�HpA�	N� A(F�޶�/�e�;�^_�c��n7G���s�Ԯr�U�V�pt7q��t��Z��t_�2�J�*���l�^�;�0温RβB�Ό�>F i���r	�8��&����<����k�@'m8��	� ) �^��妸�hxj6���H8Ա4� �@AhC5G�l��fA�-�D:v5�.oG3���1��r1y�鱋j�_��w��~��m������j�7\�*=Ŕ�"��l�6R��S@�"�@�9�����;-+��-������<�Z^�uK��D}��M�����=���u���O��Q��4��� פ���ڊ7E�@�ӂ �p5$�2�J~rf����	�H�N(m��[��j\9P b�t���XU
r>�����ipRf�)�^μ�b�L�2Wtyuɓ�����u���6@,w��vV��X
```

======================================================================
## 会话 309
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581106967995846656&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "羡慕水印。羡慕奶蛙。",
                "type": 1
              }
            ],
            "content": "羡慕水印。羡慕奶蛙。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581107078007418880",
        "commentTime": "12-12",
        "floor": 1,
        "ipRegion": "河南",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 28,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/woman.png",
        "userId": "28**98",
        "userLevel": 0,
        "userName": "招**草"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "你究竟把另外两只藏哪了",
                "type": 1
              },
              {
                "content": "_[/催眠]",
                "target": "1786531256032601",
                "type": 2
              }
            ],
            "content": "你究竟把另外两只藏哪了_[/催眠]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581108435032535040",
        "commentTime": "12-12",
        "floor": 2,
        "ipRegion": "湖南",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 24,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20251107/c986bb3f1687462a8074b50e19fea8b120251107.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260812/c58899b95e4741298ebb643d47b9bc0d20260812.png",
        "userId": "32**95",
        "userLevel": 0,
        "userName": "晨**柒"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "找到小脑袋了",
                "type": 1
              }
            ],
            "content": "找到小脑袋了",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "contentType": 2,
            "imgHeight": 356,
            "imgWidth": 320,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/ebcfc92b99db406483682523f36a7e2820261212.jpg"
          }
        ],
        "commentId": "1581109368820039680",
        "commentTime": "12-12",
        "floor": 3,
        "ipRegion": "山东",
        "isFollow": 0,
        "isLike"
```

======================================================================
## 会话 310
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394553243",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "963ea607-e4b2-437b-9097-49f4df40fa1a"
}
```

======================================================================
## 会话 311
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "e18f677d-8d9c-48dd-919b-70f7fcd91d4b"
}
```

======================================================================
## 会话 312
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581779399318937600&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "bestDefinition": "HD",
      "browseCount": "1139",
      "canPlay": true,
      "collectionCount": 6,
      "commentCount": 7,
      "coverImages": [
        {
          "imgHeight": 1080,
          "imgWidth": 1920,
          "index": 0,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/8e7381517f744784b19f97c29d7e350d20261213.jpeg"
        }
      ],
      "createTimestamp": "1797167196000",
      "gameForumId": 12,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 1,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue.svg",
        "h5Sort": 4,
        "id": 12,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "攻略",
        "rangeDay": 42,
        "sort": 4
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261022/5d3bc125ce334fdb90a52df8bcad7edf20261022.png",
      "id": "1581779399318937600",
      "identifyClassify": 2,
      "identifyNames": "攻略作者",
      "ipRegion": "四川",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": true,
      "lastEditIpRegion": "地点未知",
      "likeCount": 1430,
      "newIdentifyNames": [
        "攻略作者"
      ],
      "playCount": 286,
      "postContent": [],
      "postDraftId": "UWCHGiJ1bBbPIutVvwf5Kfa7vE2ic9qD_1797166994585",
      "postNewH5Content": "",
      "postStatus": 0,
      "postTime": "2026-12-13 21:06",
      "postTitle": "【鸣潮】3.5纪闻任务/动能投射装置/成就：一个测试工程师走进..",
      "postType": 2,
      "postUserId": "30538229",
      "publishType": 0,
      "reason": "",
      "reviewStatus": 1,
      "showRange": 0,
      "topicList": [
        {
          "postId": "1581779399318937600",
          "topicId": 435,
          "topicName": "莉莉"
        },
        {
          "postId": "1581779399318937600",
          "topicId": 440,
          "topicName": "旧梦凋零的百合"
        },
        {
          "postId": "1581779399318937600",
          "topicId": 441,
          "topicName": "3.8版本攻略"
        }
      ],
      "userHeadCode": "246",
      "userLevel": 0,
      "userName": "奥**年",
      "videoHeight": "360",
      "videoId": "80a48697f6f571
```

======================================================================
## 会话 315
**请求**:
```
POST https://api.kurobbs.com/forum/video/refreshPlayCode HTTP/1.1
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
Content-Length: 40
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

videoId=80a48697f6f571f18116f7e7e5580102
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "playAuth": "eyJTZWN1cml0eVRva2VuIjoiQ0FJUzFBTjFxNkZ0NUIyeWZTaklyNkhHQ2ZmTnUrcEQ3b0N2ZEh6Y2syTUhOZGh1bjd6YmtqejJJSGhNZTNOdUIrMFlzUG95bldGUTZmMGFscklxRjhFZEh4Q1pOWnNxdE04TXJsTDdKb0hidk5ldTBic0hoWnY5cWZGVWlkR25qcUhvZU96Y1lJNzMwWjdQQWdtMlEwWVJySkwrY1RLOUphYk1VL21nZ29KbWFkSTZSeFN4YVNFOGF2NWRPZ3BscnIwSVZ4elBNdnIvSFJQMnVtN1pIV3R1dEEwZTgzMTQ1ZmFRejlHaTZ4YlRpM2I5ek9FVXFPYVhKNFMvUGZGb05ZWnlTZjZvd093VUVxL2R5M3hvN3hGYjFhRjRpODRpL0N2YzdQMlFDRU5BK3dtbFB2dTJpOE5vSUYxV2E3UVdJWXRncmZQeGsrWjEySmJOa0lpbDVCdFJFZHR3ZUNuRldLR216c3krYjRIUEROc2ljcXZoTUhuZ3k4MkdNb0tQMHprcGVuVUdMZ2hIQ2JGRFF6MVNjVVZ3RkdtQWR2TC9xQXFRT1Z6OEd2Sy92ZnRvZ2NZdi9UTEI1c0dYSWxXRGViS2QzQnNETjRVMEIwRlNiRVpPZ2phL0xQSllMVklSS2dJL1dPM05WL2xhYUJGUHRLWFdtaUgrV3lOcDAzVkxoZnI2YXVOcGJnUHIxVVFwTlhndjhQMytCUHd1MndOQ0p6eDh1NnV5SDZTWk9rYlI0S2VFZmRnTUtCN09DVTYvdXBFM1M4Um9aSjVKZEx1VUQvNS9vVlJ6WWNIOEhjVFlCekRBUUxveEVyVzV1SzdiQ00wSWVHTWFnQUVlZXZiL1ROZ25nZnNwUzhlSW8xVzR0QnNvb0hFTStkSXNqZlUvcU8zUGpYSGhIc05kU2hieGRNdHdHWkVjdkkrMndVWDJQeFAwYXo0SEpITkx0RkdDaHYrcXJxZllTM1VXVk9GcS9SSFNJNGlpSjFTY1FYajR1cnY0UjYzZHZ0ZThKUSt2S0E0djZwSHF1Q0wrZGlqYWtwMkJ6K1ZKSVBZUG0zbnpEdk9WSXlBQSIsIkF1dGhJbmZvIjoie1wiQ0lcIjpcIjhNY0NKSzdPTEtXcUtRMXpzN3RJMm1YK0pqQVRKL2dMeUNLOEREQUREeXVFem1Lb2pucU1WUGFOYjRzSFZ4YW1meWlOejhvbUZaMkhxZWdrbVdHRlh1citacGtLeHRidHFJZUgzUHdGdkU4PVwiLFwiQ2FsbGVyXCI6XCJXdDVTUlFzaUlMSytCWlpSWGl0cHJqTjcvUzJwZzBsL2I3TzRnbE0zNnlnPVwiLFwiRXhwaXJlVGltZVwiOlwiMjAyNi0xMi0xNlQwNDoxNzozNFpcIixcIk1lZGlhSWRcIjpcIjgwYTQ4Njk3ZjZmNTcxZjE4MTE2ZjdlN2U1NTgwMTAyXCIsXCJQbGF5RG9tYWluXCI6XCJwcm9kLWNvbW11bml0eS12b2Qua3Vyb2Jicy5jb21cIixcIlNpZ25hdHVyZVwiOlwiSjZwc216aUlwWW5acStBVnhNeE5jZVNHUlJnPVwifSIsIlZpZGVvTWV0YSI6eyJTdGF0dXMiOiJOb3JtYWwiLCJWaWRlb0lkIjoiODBhNDg2OTdmNmY1NzFmMTgxMTZmN2U3ZTU1ODAxMDIiLCJUaXRsZSI6IuOAkOm4o+a9ruOAkTMuNee6qumXu+S7u+WKoS/liqjog73mipXlsIToo4Xnva4v5oiQ5bCx77ya5LiA5Liq5rWL6K+V5bel56iL5biI6LWw6L+bLi4iLCJDb3ZlclVSTCI6Imh0dHBzOi8vcHJvZC1hbGljZG4tY29tbXVuaXR5Lmt1cm9iYnMuY29tL2ZvcnVtLzhlNzM4MTUxN2Y3NDQ3ODRiMTlmOTdjMjlkN2UzNTBkMjAyNjEyMTMuanBlZyIsIkR1cmF0aW9uIjo4Ny42MX0sIkFjY2Vzc0tleUlkIjoiU1RTLk5ic0JNeVY1YllCRHZabXdjUjlXQnB5cHAiLCJQbGF5RG9tYWluIjoicHJvZC1jb21tdW5pdHktdm9kLmt1cm9iYnMuY29tIiwiQWNjZXNzS2V5U2VjcmV0IjoiOVo4RHdTVzF1dTFMNzV0Znk3ZjZxQnZ1cENzc3NjOExGd0RFRVZLQzJqb1YiLCJSZWdpb24iOiJjbi1zaGFuZ2hhaSIsIkN1c3RvbWVySWQiOjE0NjAyNDUwODIyMzM3OTJ9",
    "videoId": "80a48697f6f571f18116f7e7e5580102"
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "e00f3db0-86e3-454e-9eab-22317b203020"
}
```

======================================================================
## 会话 316
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20261022/5d3bc125ce334fdb90a52df8bcad7edf20261022.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR         \r�f   	pHYs     ��   sRGB ���   gAMA  ���a   tEXtSoftware Figma���c C�IDATx�}�յ�7�]��w�^������M'�`�@H�I#�v�K��%�TL�б��xm�뺬��6m�����B�K�@�x�YZi4#�����;�\ kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ���e-kY�Zֲ����;LB��m�a|�r�� ��G��04��"��$v� �LB�ш{I��Z�V�/���y�E�Q~ͫV����[__��|��}8- ���ҷ�Y�luɸ�A�C��Ƴ���᩻��]�H' �N�G_7�X����vx�~qIR	gW�5��}�h�����Si��I�c1$(P�$�+Ar�#/W:�v�T���EA�!$>�� �F{�kXSu�MkKg���֝jم�oC�F�FW4����N_<
��F8tqrro ��=�#���,+r����5����Uhjv5H�s0����/��d?��b�����M�["!n�J�D<E�d*�h$�"T$�������<h{ |� ѐJ��ٳ�Y��[6 �m�j8Tz8��q�U/��6E�������=�T<�xԇ�`7h��+����iHǠ֙�p�$y��P�/�i�z�V�QP��ͦE<i���z9�h��#*�4jB�,à7jЊ{�^/���9�F�^�Ǣ�������'(>�dz���%	9�I�)���@�D�S�z����%�>�� �f{���%��?�(L#9�i��P�U�t2H�4�C�q�(�R��	�˲4@ÿ���>�Onin��::��Jrfc '��3�hD7b��zq��Ŵ;rr�'�|E�i��N�����`0B���B���a����D��Ņ���I�W���>�� �~/����z
i�[���a� p
m��:�E�'�e��ԼVk�;'U�P�����F��>1��*%���Ĳp~9Qrr����!9� IyR8�x��	���������
Օ	T���׵N��g;�y{�+�(�׊���=#�
Į�9F����������V�x^E�B�R�p(ȩ��)��n����u�H(up�XOiă{��G��-� '�֐�'5�Z��˒2V��0��<W���k����=�G7"�>�%7��h�g�Mx9! ���V�V#`9DP�!��I5�q�a�q���xs/:�S�N]�ӏ��,%R0��6`Ӷ.<��>cj�r�!�T@G#|J��j�J��)�"�Cs����(Cb�Q#�v�ڞyF	L&� %I��S�F���CC��ЀD����TO�u�v�r!k�̲���u�S�aE"�����jR�c�̩��2����O��C�X<�_���{�p�^��˘v�PY{ґ6
 �%�cIt�'�@� ��5P
�_GDy2���Z�Ù�c'�E�hl؄P�#b��"���q8'̤�i��@������ch$���B�V�pd�	���A���?�$e.I��� �ד,��&p@0��$2(DR6����d�A�^��#N�4��,gp�- > �֕��Ғ��h6ՖT�;�,��ɳ&P���=(�O7�����=Z�[�Ĉ�b>��wc���4�L>�30PJ����\_f}OΌ��/����M�	X��7��`��S@H$R�`-��9F0=@���C8���P^5�(Ja��#xkG#6�b����� �:�j�x�\�5F�*�T2y�ӄt��D,ҶZBZ�N �T2%�s�7�N%�n7FF1����0g�E'Ѳ�_0��qMt�F-��<�1~�t�_Z��q�NR_���YG|Z=�B�03�
�N�Æ"q�R�#4���$5�XPր�ٗc�ٟC*�W��i����FbX s~��`HM��M��s�'�P����uF��]G14�
v�k
���q��3P^9��Q��F4����?�;�M�Q_�D����D�@89����F��M���p��OFZ�q0Ћt�N��Y��h��f�0��Х��F�%���zz-N�e�?a<ړ?ߨ�V-�[�is��.'�$��y����)�N��p���i�Ks��#�T�d��D�%i��lW	��$0��&�w`�y_Dn��FLr���#"�r�@���Y�jJ/��04��`6Q�`��ߌXBG�/H�`�}���G�~��1TU�`�S���p�/��o�������8�#G��<��{�ɸ8|��/�!"��"U�fA��V3�@�"vv��, ��Zh���v���J&���~"3۹b����.K~p� ���$Ǘ曌uK�?����.�Qȭ���F]	�Q���C_�W���a���BO��p�Yz�N��6��<�ӟD��aԩ�>�4�J�9b'�]�ҩg"����	�)H���"�#�\(@��S���j@H!U�;z=� LQ`��hc� ��0'׎��,���ۏ��#()-CQi��V�i������QrO(ߚ`|�@dc���AB��4�M
�����S� ���j��h��e(q����>�ށ���hc�a}4]�����`��EW�ׯ�ê�o��PU.�E����+��=��������֝{�Ř<{2�z>u��Ӄ�,�x#��7��t�N�y�Ld_� ���{�:r
�ȥ�i�x?�N���΁!�9���6=s�	e�&���(���ː[RD~>�Dċ���}nr�8*�ՒCQXa.��,BH��H�D@z|ع��PJ\��v3/���o��b�q;��,�V�����"�@����#�䜉p��A'fR��	�� %R)��(���_��y�v;�� )��|�Iğ�@$���L_O�\����_P�p@�[m5����,���{�i�׍f��mh�y<�!�Z��t[\+�s���e����v
```

======================================================================
## 会话 317
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "6a1ccef1-9080-4dd5-923a-465e67e60bdf"
}
```

======================================================================
## 会话 318
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/8e7381517f744784b19f97c29d7e350d20261213.jpeg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 	

			

		
�� C	�� 8�" ��              	
�� {   !1Q"2Aa	BRq#Sbr�������3TW�����$4678CUVcstu�������%5DFdev����&'(EG������f�����)9HYX����            	�� V 	 !1"2AQRaq�B�����#3STbr����456Us����$7C�Dc����'E��&��   ? ��S:�] #���*��h����rF]vF��r��8N�j�W'�F�L�����([�ܬ.g��D r��[�ME��#2W|��""E�Odi)�dv�;�ĝ��B5jZr��+������Fh3� �c��r�R(��+[(���(V���⭥ܭq@�_��h����25lV[�8���@n��ڇ!�P4��3Wľ"Bp1�� �(]ǼT���S��x�� ��\g&W�y!<���䞱#@�M����o�CЄ�Q{��%��=���#��OU���S����XM�X�p�I��io�.�B[�!��/!���$mE�D���AP��������\D��&)�	9C�@q�/AB���gWrǾ� D~�3eb�����
2!<LHD|E=ψ�����nd"���]a�j-	B22.�����X��5���rs��"Yp%ۨE��6eۦ#R��3� �Q��rI�L	g/��Ff{�ص,��K�X�h�-�[��	��Z 4��+��	I+2���
��f����tc	�:�P�(Y�%B/�JM���T�ȉ��E�o��NH>���\§��CB��E2+�VB�M�`܇�\�+����W=5bl�� �KY}n�_��Jh	���(r"������s��&��;!� c ]
~M~�����9B�!� �C�^����zj�A�n!2���,�7&�MXCB�5B��\Cr���h_��̋��V)&��.)���E�T����E%�����t�@�!J��q��b��\�7�-�z�Mд�
מ"R�<\]`��[6� \�6��(��5B��n�ܽ�܂M~��rk�Ň�Oh2'����!��Qa�K��Od�E�30�r#��g`���Q*0��?1^�Is�L�舰��ܫ	�&_���А*�m�j�R��K����fEk8wt��Ht��0w\B��a�*����̃ �k�.�2� t[�����4��(WG�'%� �Di;}QB5 �5b�L�1�>"DT�i}&��X�� ���K0�E7�F �N���XR�+�Sk؅�� �!S{�c����X��#�<��!&$JL ��"�2�xS#-L�)`䑙Iks�
�ic �NM�h�%n3�v��;oh;jf!6 ȣ#��HV�ļ��0��[\�Yr���,���*'/bp�&��*jی)b%��B�L�'��NF�n�)q
��T��Ρ"|�B.�z)����C�o(0�p� OP�4��1�e�Ŭ1�����48�(T��4p)ͷ=9B#i�>��̇�1IE�U�Z�?�bu6�̦$�;/�PCJ��11!@ʡ6,���*�1B\��O�,YU�i_�(I�� �4��Ы�Qa2+�ŉ�-�n��j�М���EFP��q��em^���i^��1'�@�Oi{������X��+�+%��\Hk��L�*���B�֏�S��.��@s $�����_Q2Pa�n�,1(0콦*��[pSc�I%�ih�q�.�[u��\Aeq���<�U��_q93�`�X�"s�É
�11$��0�L���b�yd�^� �3�V�k�2
�b��e���}vE]jL-��$]JBE���\�aPP��b��]@ԉ��{�X�CJ3���J�!���D#d{�5�G\�6�_�(�M�vu
�C ��3�"�1�v(�*ԍGr1HU�f.��IU��%i��c�J�|���,��5�[V�� e0��[�4�~��e2	{u	2v��� �HT#�S��*[�B���*H����z�a���2�Q�/�N��Se:���B�5
cN��a��<̭`�� �@�pT4�. 2+n6 V�!V�����"Y�tK���g����d��X�c��  H �\{@t�A\��-_]�d�Zy�j��E	E��A\�NF�2��bD�b�B�"oy����bÉ�-H���@�l.��~���;t�!&���Z� �S��Z(Ff��������\�1��
�W�W��|@,�B���q!Z�`�1�0��pC!�dD[�HD�[�!�z�w��L��\D�ܷ�Z�4��SI�xy7�P�N�ŗ1dA@ 	 �C�M�N��%6��*Pޛ��݋pv����b��y��{�0z��j]�*��S��"5�
```

======================================================================
## 会话 321
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581779399318937600&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "这么晚了还是明天再拿成就吧",
                "target": "",
                "type": 1
              },
              {
                "content": "_[/心虚]",
                "target": "1786950944546169",
                "type": 2
              }
            ],
            "content": "这么晚了还是明天再拿成就吧_[/心虚]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581780376360427520",
        "commentTime": "12-13",
        "floor": 1,
        "ipRegion": "湖北",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 14,
        "replyCount": 1,
        "replyVos": [
          {
            "createTime": 1797167630000,
            "hasBlock": false,
            "identifyClassify": 2,
            "ipRegion": "四川",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 1,
            "likeCount": 13,
            "newIdentifyNames": [
              "攻略作者"
            ],
            "postCommentId": "1581780376360427520",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                "children": [
                  {
                    "content": "可以的，早点休息",
                    "target": "",
                    "type": 1
                  },
                  {
                    "content": "",
                    "target": "",
                    "type": 1
                  },
                  {
                    "content": "",
                    "target": "",
                    "type": 1
                  },
                  {
                    "content": "",
                    "target": "",
                    "type": 1
                  }
                ],
                "content": "可以的，早点休息",
                "contentType": 1,
                "imgHeight": 0,
                "imgWidth": 0
              }
            ],
            "replyContentStr": "可以的，早点休息",
            "replyId": "1581781216842584064",
            "replyTime": "12-13",
            "reviewStatus": 1,
            "toUserId": "33913030",
            "toUserName": "c39a3j30",
            "userHeadCode": "246",
            "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261022/5d3bc125ce334fdb90a52df8bcad7edf20261022.png",
            "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
            "userId": "30**29",
            "userLevel": 0,
            "userName": "奥**年"
          }
        ],
        "reviewStatus": 1,
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/badacdc4f65642
```

======================================================================
## 会话 323
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20261202/badacdc4f656429682acb4c24ab7e86f20261202.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   ��ߊ  
:iCCPsRGB IEC61966-2.1  H��SwXSw>����J�����l� "#�!S���$@!���(*�E���!u"����� ED��*.}����>���_�?�}��;���y�s h!"q��)�I#���q�	lb�@���ْ�(�h �@_.;;������(�W���l���ʗHe H8 8��| $ 2reE| ���)�4.> �P��|ڧ���S��b ���D�)P�N X�#
 � (�	s�k `�!�`���B^6 ���˄�T �- Фё\ � -���..�)��fIKE)�2�ߜm���as3�2�U8��Γ
�ܬL	O��sϟ��Ж��u�sqr�����B��z����3{��3���G���j 8 ��?b�Z�h��#f�@9����~X�yI��$�66����"!�Z!����	� _��Z���a��y�[�?+#K.egKx|!��C�����"��B�P��cD�\�8���D2Q��-�'�e�_�y��Q���A��	��݀cPKܥp�w�B�1�ؼX���s�	����@��lQʧ:nd4�/��|>S�%����M�C0+�gpO�� �h��y��T�)��2XP�a;T@5�B4�ah�cp��%��pa�8��IA�a ��b�X"����"!H$�$!)��#ː5HR�T {�:�[�(r���!7�!d�y�b(e�:�	j�rP/4�F�)�Bt	��nB��� ڂ�F/��� ��� �b,L��8��dL���
�R�k�ڱ.�*6�=���8���¹�p�q|�B�
�F\� �׉���>��xm�%���ç�s��R�>|3�,�?�I XS�3!�OH#,%l$�$4N�Ä	"��I�$�È<��X@,'$�$^!�_��$=�=ɏ�@��H��z�	��(i��B6&�����br1���N�%��')�S�;%��FYM)�4R�R�P�S�T�5�*����QQ�S��ohj4��H��6���N�nҞ��t�'=�.�o�������_+1����J+�*�Z��(=U&++{)�S^�\�|D�W��
Y�D���SY�R�rT�ʄ*C�N5L5Su�j��ՇjD55_5�Z��^�3j��a��2��5�Z�Y���4e2ӘE�o�=�qu5���1��+Տ��0�	+���*ff��Nљ�5E8eÔ�)W��Ҙ��!�(�h���x�����L�ܢ٪yW�e�����K�֓�̩nS�S��zKնЎ�^��W�[{BGW�_G�S�sF�.K�S7Mw��	�1=��L=��6��z���l/v�������З����џ405�m�g�dpאb�1L6�f�a8n�gj�̨��1٘c�j�ø�����I��:�V������KLL���<��՘]3'�s���w�_�@--R-*-z-QK'K��N˾i�i.���j�]��YyY�X5XY��C��[����$�l���`�h�a[k{�N�.�.Ϯ��W{{�}��5����J�6�g�-���~Ñ��α�񽓳�ԩ�i���9ɹ��:��	�l�w��x��t9�����U�z��7+�t�z��3Lgg��v7p��q�ɞ�4s��A}�G��}OCO��>�Q/s�4��^O�m����ޯ�����S>���O�O����l�
�{~~)~~����K�O���\�	���9-��GW��������A�[C��2�%��a�a[��/�>�Q� �.rYdW#j~T}��h����۳�f�gw�(�$��ż���-����[w)^+^ߖ@L�Iؗ01�w��9#����sM�.�{a�ּ�y��+���?��O�M�Oz����&.�Z0���w�<�cBwa�p4�=�$�a�{�֔�T����'"��B�,- �:�UzX����M��̤̣b5q��3K7kQV��RR \�p��qi�t_6�=7�MƔId�r3�Z�P�̜ʜ׹1�G�./�^l�x���%~K�^�[�_ڱL��eC˽��Y��X��c�����#��WXMY����<ۼ��kb״����^뿶�@�@Zp}�ۺ������=6�o�P((�Xd[TZ�n#�ů�*����M=�NŻ66�7l��r�D�dI���Э-���
���>�����;(;�;�B��ʍ�7���H����l�Ү�P�j�`�]���u���������OK�IM�^�ޜ�jcj���|]�Ok_Ѿ����D�s���׮/n@�c^��盶F��=M���CpH~�ѷI�>�q�s��;�漢ͅ-H������������AG;��ڛ���~�1�c��Տ����?��䒓�$���N9=�1�����3�:#:{��=��ܙ.��������z��E���KN�Z���p���ǩ��׹�������}'�x\9}���k��.�����=p�z����of�|v+����Uw�w
��-��}��G�����uߏ�{�?����ލ�?�?(��{h��ؘ���Gs�<�<�|R���UO͞~���/��q�#Ϥ�>������/������2����ך����z�vt2��]�{����?������o����Ũ�B   	pHYs     �� GhIDATx��}x\յ�:�{�^,Y�{766�k	�'/y���������PB��`c�{��k4�����[6`l����D�4�r�޳��{���2dȐ!C���7���!C�2d�}Ȅ.C�2d��	]�2d�8 �2dȐq@&t2dȐ!�4�L�2dȐ!C�i ��eȐ!C��� 2�ː!C��dB�!C�2NȄ.C�2d��	]�2d�8 �2dȐq@&t2dȐ!�4�L�2dȐ!C�i ��eȐ!C��� 2�ː!C��dB�!C�2NȄ.C�2d��	]�2d�8 �2dȐq@&t2dȐ!�4�L�2dȐ!C�i ��eȐ!C��� 2�ː!C��dB�!C�2NȄ.C�2d�P��/@�'�1��@)�" Źӭ
��!���*����&f5�U��d��4��i�ר�P�C���+�tZ�P0�`*�*�
0p
```

======================================================================
## 会话 324
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/product/emoji/0709cc3877cf471582a82f3b3fec742f20260817.gif HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
GIF89a� � � A6:���՜�����������ت��x_e�y����o��Nc�������   ������                                          !�NETSCAPE2.0   !�XMP DataXMP<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.1-c002 79.a6a63968a, 2024/03/06-11:52:05        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:4e2d15f6-8c4a-8140-8a23-2968bb1198c8" xmpMM:DocumentID="xmp.did:65E49827803611F1A5B4930CB7BCB183" xmpMM:InstanceID="xmp.iid:65E49826803611F1A5B4930CB7BCB183" xmp:CreatorTool="Adobe Photoshop 25.9 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:f94a4cc0-8d14-6243-a141-8e4e9a64681e" stRef:documentID="xmp.did:4e2d15f6-8c4a-8140-8a23-2968bb1198c8"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>��������������������������������������������������������������������������������������������������������������������������������~}|{zyxwvutsrqponmlkjihgfedcba`_^]\[ZYXWVUTSRQPONMLKJIHGFEDCBA@?>=<;:9876543210/.-,+*)('&%$#"! 
	  !�	  ,    � �  �`$�di�h��l�P��tm��)O���p�8 Hq�l.! ��tZ��d@�!�jv���Ƈ����x+V ��5�Skr�+mHQ��N]

�_���0HyfF R{O a�1�z\���;o1;	��C[�;k�	��1���	Ȣa�����YPo���ж�@<�;���a�c�����	Q��뎶5��2U�8|M����OX$ |�̎X
�t@�!���C�U����2���
�e��h�JF,��a�I)B���� ��^!yP/�O�5H�3��S�� $N @��%�nE
�ذ�vJ
��#���{[pb�����]GK����P�J�[����������
�$}��`�I�ɉ�M����H,s>�eB0���	�8��"�>8f�'hKHO��vXȒ���g�s���tF1J�Փd�\?�0H �u����s�h�\�lˠ�ZQ���q��g�P@?D7� �q�]�eHv'��B�v�1�e�HB��gS��@�䘀t'�h�'vh,�y v�@`hFƑ����ׇW�\�Q:����9
5Ec�YyRU�)�U
 �LF��ql���ylAM�xlG�=Bg�؏Q`4�I�,FO"����!y��������e�6Y*�^@ �PF jjVZN+�"����j�9N���zuk2�*�-aXl~KZ��'�ҙ�?��+��~�[F�G��YZ�W��
�mz����a��vN��+4��'n]�(�v�:
�)wR�j/��zA�9zҮT�Ԣ[�p���R�Sƽ��M�E}�5
�!�' 0���J�9l�'H �F�㤲�N�O'6���~�`4���D�L�&<ʃ�}q�T�
�s�B���S�kl3Em6�0N��l;�0�� ��=��3M>s"�>��A�������W�g�]8⌻5�q�,�Ç؝w�Nj��: ��X�<��x�7k3�2��8S��n�,�G�Z�' %bޣ:�W�9��*�K��F��F�L��0]��<����pyݥc����' <ndI+����#㝎9\����Ƿ�[��P���K&�� ��Ύp/��1䶬�5mB�0 3t�$�5(�3���A�j�@���&�����O_P�$��g�P���u�7��Ѣ�����ʂ��̾��&��X���	 (�9��"x<y�aJ-$@ ���5�)6��S��:�JϢ<���Q>�sE=<a�|p!Ef��ʜ�W��&������x���@�-��!"N� �������2t�B��	���<�H��4���%2�&�t~�Yiɽ���=q�qq��o��~j��I��:�'1�aP�R0�F�7��į4R�c:@�0y5BA�(�~u��:��q�q�K]��8��O�~^�a�Ʃ�/��.�h
C�᳈,���W �r�t��Z�&�F�0]� �dU������z���	3(� M� �r���8�EA�_�,��&,�6�Y*LB�9d���ٍ ���@�����Y���)NQ���ti����"Q�
`�')X8UFl����;O���<�K�Fp#�U�:ֹ�q��Y�!�����#�Ik�3�egB�kA����	_�PS)j���h�Ѭ�T�٫n��	�
�1�� ��Yg��|l��Q#���2l���œ(��z�$~Ȓp�Un��	���o�ga�\{�iM�e�/�6Y �0
```

======================================================================
## 会话 329
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394555379",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "c9e07a45-509f-43b7-b306-19719884b9cc"
}
```

======================================================================
## 会话 330
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "d83d2fc9-6fd5-40fb-a0fc-9504baa6450c"
}
```

======================================================================
## 会话 333
**请求**:
```
POST https://api.kurobbs.com/encourage/gold/getTotalGold HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "goldNum": 3400
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "dac28095-ab2a-43ae-8f7f-68f7020b85b1"
}
```

======================================================================
## 会话 334
**请求**:
```
POST https://api.kurobbs.com/encourage/level/getTaskProcess HTTP/1.1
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
Content-Length: 24
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=0&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "currentDailyGold": 70,
    "growTask": [
      {
        "completeTimes": 0,
        "gainGold": 240,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "关注3名用户",
        "skipType": 3,
        "times": 1
      },
      {
        "completeTimes": 0,
        "gainGold": 80,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "首次兑换奖励",
        "skipType": 5,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 120,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改头像",
        "skipType": 1,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 60,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改个性签名",
        "skipType": 2,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 200,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "累积社区浏览3分钟",
        "skipType": 4,
        "times": 1
      }
    ],
    "dailyTask": [
      {
        "completeTimes": 0,
        "gainGold": 10,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "分享1次帖子",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 30,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "用户签到",
        "skipType": 6,
        "times": 1
      },
      {
        "completeTimes": 3,
        "gainGold": 20,
        "needActionTimes": 3,
        "process": 1.0,
        "remark": "浏览3篇帖子",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 5,
        "gainGold": 20,
        "needActionTimes": 5,
        "process": 1.0,
        "remark": "点赞5次",
        "skipType": 0,
        "times": 1
      }
    ],
    "maxDailyGold": 80
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "6f7bb86f-7072-4cd5-a6a7-fe05fbf97fbe"
}
```

======================================================================
## 会话 335
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394560433",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "7be14dcd-db29-4635-a989-d8573927ab16"
}
```

======================================================================
## 会话 336
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "ec91bb82-308e-4bc7-8f3a-48f76e1027de"
}
```

======================================================================
## 会话 337
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581106967995846656&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "5168",
      "collectionCount": 273,
      "commentCount": 27,
      "createTimestamp": "1797006876000",
      "gameForumId": 11,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 2,
        "forumType": 1,
        "forumUiType": 3,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/tongren-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/tongren.svg",
        "h5Sort": 3,
        "id": 11,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "同人",
        "rangeDay": 7,
        "sort": 6
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20251204/d849c1ccc93746a48822bf64d4b547a020251204.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20250902/48739be0f35544c09eee98b357b8b92820250902.png",
      "id": "1581106967995846656",
      "identifyClassify": 2,
      "identifyNames": "同人画师",
      "ipRegion": "四川",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "地点未知",
      "likeCount": 3336,
      "newIdentifyNames": [
        "同人画师"
      ],
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "这次放了三只",
              "target": "",
              "type": 1
            }
          ],
          "content": "这次放了三只",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 2,
          "imgHeight": 4678,
          "imgWidth": 2480,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg"
        },
        {
          "children": [],
          "content": "",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        }
      ],
      "postDraftId": "PaefIxcupSUCr8Lp4tRkSZCBcuUuVTOG_1797006845968",
      "postNewH5Content": "<p>这次放了三只</p>\n<div class=\"w-e_img-card\" data-module-name=\"img-card\" has-delete=\"true\" contenteditable=\"false\"><img class=\"k-img w_e_network_image\" src=\"https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg\" width=\"2480\" height=\"4678\" img-des=\"2480,4678,https://prod-alicdn-community.kurobbs.com/forum/da2cca42ae5d4cad842a43b0cfe8e56320261212.jpg\"></div>\n<p>&nbsp;</p>",
      
```

======================================================================
## 会话 338
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "7b10553c-b6f0-4c0e-81ab-619f9184ccc8"
}
```

======================================================================
## 会话 339
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581106967995846656&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "羡慕水印。羡慕奶蛙。",
                "type": 1
              }
            ],
            "content": "羡慕水印。羡慕奶蛙。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581107078007418880",
        "commentTime": "12-12",
        "floor": 1,
        "ipRegion": "河南",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 28,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/woman.png",
        "userId": "28**98",
        "userLevel": 0,
        "userName": "招**草"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "你究竟把另外两只藏哪了",
                "type": 1
              },
              {
                "content": "_[/催眠]",
                "target": "1786531256032601",
                "type": 2
              }
            ],
            "content": "你究竟把另外两只藏哪了_[/催眠]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581108435032535040",
        "commentTime": "12-12",
        "floor": 2,
        "ipRegion": "湖南",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 24,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20251107/c986bb3f1687462a8074b50e19fea8b120251107.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260812/c58899b95e4741298ebb643d47b9bc0d20260812.png",
        "userId": "32**95",
        "userLevel": 0,
        "userName": "晨**柒"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "找到小脑袋了",
                "type": 1
              }
            ],
            "content": "找到小脑袋了",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "contentType": 2,
            "imgHeight": 356,
            "imgWidth": 320,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/ebcfc92b99db406483682523f36a7e2820261212.jpg"
          }
        ],
        "commentId": "1581109368820039680",
        "commentTime": "12-12",
        "floor": 3,
        "ipRegion": "山东",
        "isFollow": 0,
        "isLike"
```

======================================================================
## 会话 340
**请求**:
```
POST https://api.kurobbs.com/encourage/level/shareTask HTTP/1.1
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
Content-Length: 35
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=3&postId=1581106967995846656
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "msg": "请求成功",
  "success": true,
  "traceId": "8fc788f4-8d28-49ce-93fa-bd26d6994c85"
}
```

======================================================================
## 会话 341
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394568711",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "39c57bee-e5ed-48e2-8fe1-a3132eb58c51"
}
```

======================================================================
## 会话 342
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "bd445348-4519-4779-92c5-348910f136ec"
}
```

======================================================================
## 会话 343
**请求**:
```
POST https://api.kurobbs.com/encourage/level/getTaskProcess HTTP/1.1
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
Content-Length: 24
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=0&userId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "currentDailyGold": 80,
    "growTask": [
      {
        "completeTimes": 0,
        "gainGold": 240,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "关注3名用户",
        "skipType": 3,
        "times": 1
      },
      {
        "completeTimes": 0,
        "gainGold": 80,
        "needActionTimes": 1,
        "process": 0.0,
        "remark": "首次兑换奖励",
        "skipType": 5,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 120,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改头像",
        "skipType": 1,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 60,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "修改个性签名",
        "skipType": 2,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 200,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "累积社区浏览3分钟",
        "skipType": 4,
        "times": 1
      }
    ],
    "dailyTask": [
      {
        "completeTimes": 1,
        "gainGold": 30,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "用户签到",
        "skipType": 6,
        "times": 1
      },
      {
        "completeTimes": 3,
        "gainGold": 20,
        "needActionTimes": 3,
        "process": 1.0,
        "remark": "浏览3篇帖子",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 5,
        "gainGold": 20,
        "needActionTimes": 5,
        "process": 1.0,
        "remark": "点赞5次",
        "skipType": 0,
        "times": 1
      },
      {
        "completeTimes": 1,
        "gainGold": 10,
        "needActionTimes": 1,
        "process": 1.0,
        "remark": "分享1次帖子",
        "skipType": 0,
        "times": 1
      }
    ],
    "maxDailyGold": 80
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "64405a07-1536-436b-8304-07981d6815a8"
}
```

======================================================================
## 会话 344
**请求**:
```
POST https://api.kurobbs.com/encourage/gold/getTotalGold HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "goldNum": 3410
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5fb41bc8-cd14-415c-b4ce-ef18e443f77e"
}
```

======================================================================
## 会话 345
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394574564",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "26d499e8-1d80-4c7e-9c74-4b675bc117cd"
}
```

======================================================================
## 会话 346
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "38d861d1-ceaf-4337-841e-950180743c69"
}
```

======================================================================
## 会话 347
**请求**:
```
POST https://api.kurobbs.com/forum/list HTTP/1.1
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
Content-Length: 95
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=9&gameId=3&pageIndex=1&pageSize=20&searchType=3&timeType=0&topicId=0&needToolCard=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "group": "recommend_b01b",
    "hasNext": 1,
    "hotTopics": [],
    "postList": [
      {
        "browseCount": "12388",
        "commentCount": 115,
        "createTimestamp": "1797072199000",
        "gameForumId": 12,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 2,
        "identifyNames": "攻略作者",
        "imgContent": [
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/69b62b6118af408f9f6cf038f019bfbd20261212.png"
          },
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/77d7731eec9f4b2fa25d2dcc5b767e4e20261212.png"
          },
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/07f71d58fefc4bcaae2bed95bead6ba720261212.png"
          },
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/5e5d983fc1f9460cbe75dde50986a74e20261212.png"
          },
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/63ea22071dfb487a8c34df3a81af5c0120261212.png"
          },
          {
            "imgHeight": 1600,
            "imgWidth": 1200,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/0e5d4ac0824040eaabd1215f0aa652f120261212.png"
          }
        ],
        "imgCount": 6,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 3577,
        "newIdentifyNames": [
          "攻略作者"
        ],
        "postContent": "[{\"imgWidth\":0,\"children\":[{\"type\":1,\"content\":\"\",\"target\":\"\"},{\"type\":1,\"content\":\"轩儿Xuaner已经为各位整理好鸣潮V4.0版本的前瞻笔记，请查阅~\",\"target\":\"\"}],\"imgHeight\":0,\"contentType\":1,\"content\":\"轩儿Xuaner已经为各位整理好鸣潮V4.0版本的前瞻笔记，请查阅~\"}]",
        "postId": "1581380950288863232",
        "postTitle": "鸣潮V4.0版本前瞻笔记",
        "postType": 1,
        "reviewStatus": 1,
        "showTime": "12-12",
        "topicList": [
          {
            "postId": "1581380950288863232",
            "topicId": 440,
            "topicName": "旧梦凋零的百合"
          },
          {
            "postId": "1581380950288863232",
            "topicId": 441,
            "topicName": "3.8版本攻略"
          },
          {
            "postId": "1581380950288863232",
            "topicId": 123,
            "topicName": "攻略"
          },
          {
            "postId": "1581380950288863232",
            "topicId": 445,
            "topicName": "安娜"
          },
          {
            "postId": "1581380950288863232",
            "topicId": 446,
            "topicName": "露希尔"
          }
        ],
        "userHeadUrl": 
```

======================================================================
## 会话 348
**请求**:
```
POST https://api.kurobbs.com/user/signIn/info HTTP/1.1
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
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

gameId=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "continueDays": 2,
    "hasSignIn": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "2d98fd36-2b31-4689-826d-b29790db30e5"
}
```

======================================================================
## 会话 349
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/69b62b6118af408f9f6cf038f019bfbd20261212.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��              ��    ���{5!'��RĎJ���R��6�=��bJ�~]�G��U+Jy=���N�<͝�΢���e��M.J^���na��s���[�U��T�1�AkJtB�	��B�j?$5Qk�v)�o�ns}�j���7�s[�Ij�T5KKh~��>���4�3���zO�۵��Λ�Ӽ���q�bSv_:�ښ��)�ts=\q��J���[�
|^�]YɎ��XS��|���~�]]~t�*Ɯ�q�u��xх��~9����E�j���`a��裗���6ij9�T���>!j<z!��lSo;���eCo'[�i5�u���1W;}D�ɍ�����:�4�Z��j9��ݑZ�Pi0�f�^��̑a-'KG�y������mWO��F)mf�r�Ͽ�����⻖��3���Нr�\�̣�d��Ai]7���ګ-2[LU�y	�b�a���jH��pzr�w���~Sv<��ȣ��n�9��g��v�㬦j[j��Q}�g���'θ���z��u�[{�h��O7ҫ�Z���T��F����H'�^�O:��2^ƽ�~�_�vނJi�6�O����ßL�/FЕu���MM��X+5mA=�'>J�?fq�!�{u)�:p��UK	{�t�̵������X!/Iy�J��7_mA/\���.lQc\t~@�){>/F�툜�����ɾo���e|�R�Z��I����
���s�y��E@�W�)-�zl���Y7`�j&�c���gឌ:ቫt'��.ح\����P��D�� +o��/����:�m2y�׹n^��j�5�U}/�im��L{�{��GsSx�K/o�nkt���7N�����ΰ�]���^�mvsg�u�+C������1{���I}l�&�ԯ�v��,2N^�\��/|,W���9�7����]��E�f��=Z�zC$�e�Y1[[��.�|���ȷ}{�;�}A����������?M[_R���OXjh�ۏz���Bx��c-5�/��ꬳ���,r��缯��l����^�k!�賺:#�R�M�.�m�|^����O�����X����κ|�^J�ѝ0�n��V��-ck���'��ɫD寪���q�U_�a����e��lܘ�l�~š�(������h��i9������|[$,�l�ح���d滫lF���t__:���}/6��MS~��뾁گ�a��Ì�|f]����]o�1�7���[�w���G+�Z����#KE:��ua�cl�j�'��dS��e��թG�雍��^A׉󎈷��k�r�[���e�q��z��>2�v�΢q�<��c���8}u�6�U�W�1�.R_H���1TZ��k�.�u-c}<q��fV�{&Mvr��tHN�+����v��QL��+�f^t�Ǭo���RH���������y�׷J�~X���S�&򖏙Z��L����;JnZ��^��b��1����ysS֙���u��?D��^��&����Ʒ�����c��y#vil�s}�V]��4���ڴz��L�okSwW��KK�M%�u�<5��'��qY����LK���Ii&��KQy��;���R��Y�g~1%n�Lt�_Z�G̗3���)f/$��g':���Ϣ�u��#'����,�d� ��(��9Y�\��k.^����&�������o'x���%�[�f�F�Ɣ���V��(�c�&��\��Lr-���������_�_a�d�����+'cغ�5�5KِYY���)Q}G�=����LS���y�9v7� (r��;��q|���:�ncÔ��=�/�[>��ZJ�����L���냮��s��{������浙MFr�����2��疄׳�(O�����)!�3����k��zh��w��*��8������B%��4���������=�v4:ΎZ-V�bß���<���͵����~����}3���x�,s|4@��Q��&��6����db�Z&v礖ލ���w|���I�u4ٛf�GW���3��VyD����+Zb�g���'���0�Sui�fϢ2�k�f���2���i��C�mΗҰ��5;]c�ݳ$�)�����k��8��J(����������PX�2��a��a�����n3|��/�g�U�t���<e.�Ó�s���h��Q��̽uk4���R'%�^���K/���T��Z�s�ź/m�$�=���s���%l�|��=5׻M�z��S+{4�Q;�3V�[	��M�o1���k-�l�'i
�t����]M�����$�gVi&txj����e���Xi�X�[�~D|������E�¦j�-k�+g�����Xz���֫f�x��H�V.9�%���%_���,�2֑{�+z��("�.��g~��U��3"���{�'�ӎ&ۊ�b]Jbө�Q�\þ�?�u�-��_'��Ֆi���lJ���d sߞ&"�_�M�f�pg�3�"Z�Fy\$�Pߩ������bW���a�x?�>p��.r�3��X�_F8��^9�c� ��K�c	|�:9   �+���Sni
�����zcic���5�3b�RV�@���^P���9�I#�j��9�gL�����W��pԢ�nw�<x�֠��ޔƫ�eˏb�Ƨ�e�ff(Et� ��    /���`���ֈ/=m��T3-.j^���W7o�ϡ���R�'�V���<�M���p��G��n榣U�L������e���^�V����R���v}uJ�i�}}��j�4t��=V�娛t�օ�n)�ջD��U*��ޫ
Ҭ�     \��鏾Z�Y�ڜ�鄗�.���V�%����z4�򏨾�*٦2֢��T�g9���5�z�7���������l��g�YA_ڗ�7S����Ŋ[�(�����e�g�������{i��j�OAl�o!�����9`     fTD7cFI��E����\|���T���:�[�"�5����9_����,����|�Wb�f���s������kS�5
```

======================================================================
## 会话 350
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/a46f14ff8ff242e08e3f34919e80ad1120261211.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��              ��    ���R�!;]�!��I�*���<陼ih��w9H��z�������/f{΢yz�,6����Z�v�3�e��b��zКnt�j���n6��v=����G{Z�l;��f{����M�w�˄�h,փ�|M��^�/�L����Mb���Gy���`t���S2>u��Վ�4�,��\q��&^���n����Ɇ�f"R��ȭm��c�?�Β�Y��#]�Ν]ib���	��=�[�ʋiU�6.�ˠ���æ�Vo-9o�!�=����s:���@�w�N���bu���ƶu���7�դmf6��*��uO0iES|��t��:9�p�QQ2�8�Ӭy��C�cab6�����40���s����c��ֿ
sJ���������+��ٺT��"���&��+�\��g���[Uֹ[�Ю���<�n#{�����<��S����cv�LvW3F�NZ5z���q4R|s͙vd�_n���)<�H\R��=0�ַ֒#�Q�������e\��7����r�F��B2�vY���/WϦZ��)h7Y�eɣd0��نz�Y�C��?fr�幊a�ua�ST���z
��_]�/T�l(Uĭ�$��n�ڂ^�3�j�Hџ\tj
�g���7a<�6a� F�o�皒���O�����>
ڝ�A���g�t1�����Ts�J�{>?�Z���l
�X�/:�����X�l|�7���-й�L ��MqWS^��^���>c��ӑ2�h�n^�Ɗ��\�H�i!KZf��U�/F�4�J��W�g�Lv�����LV�9�1�=\ëܳ�͟u�:H(�D7��!~zM03ՕU4U�5�oB������H�^^�'�]V�>\әOb��|��-�%��T���	$���T�Y�=�ݾK�ˊ�����3��N�������>Q��-L�W����3��~�Zke��W�)�9� �T6��G�l��c�ܸ��%�� a%�G���_Q�^�}����J~����X��2C�g�z�r�`l��Եh���Q��e~�%Yl�i
�q��/Y�$.\v�9&;�Iʡ�Q�J;����CIͨ��u�lhC�tf;=7;����+�=p*Z)�J��cY��E&z���=�ta�D�O,Ŋ�m�E��1�?��~��h��EϠ9.ک�Z�2N�����e��h֨�;^  ���;<n�V���\�;��ޓ�;���do����<ں�eU�]��+��>6.�+�O���~h���ҡ��f�2v��\�=%�1z�(�.�Ō��E]��ek�b�dӝ���])�D��k��"�CK��_t���͎�XI(V2@�yF�A�	r�?]r�����C;b�l��J�X����K��L�MC+�3g1mk�b���dOt��)\�O%�^r�ҳ*���e��=~���}���4v�-Hu��Jc���T�����g�&�6+:�GM� �ۭ�-y��'���W�j�')u�b\�� Bl���Q^[��KpU�B�8(,I7E�<ү-֝#l�6����&�~z�b��3�@=�GD,��qMr�A���f��V�.K�u��sGC�x}~N��1��Eݵ�:
�>��&2�*6��#=��kک8��9-@��MEiG�.:�A��I!:̳@JP9P6k)]WZ�kK�P*��J8��=9�݂�}1K���o4N]��ɮV~��;m��P�۩n��(�A��^��B�T���l�v��-v�}p�|9N~�ʛ[O*��ܦ�;x��M�2��R�9Fg�"!t��������㧋���3ͦ9�&˒f21�A������4�đ���Rک�~�~�uoD�6��+q��eϛ;��͛�;�ÿ�yo=:����Y��RT#F}�!��6=��碒-8Ā-���=>�wcsS��Se��Z��ѓ!�D.�)גrY�OV&���Qj�,g�%5�QT�\�Y�C5E���K�0��^�ӱڳ���)�]2v�/G��T�Z�.��8筷�����
���gY�Z�^�z�@'RJ��SUۗ��P�q��.�i�Ÿ́���es��S�]��T�Qֹ���i�d��k���3=��ۭc��u�Q��MS�U6�?�q��/������R���\�-�����R����w97ƽ!�O�HA::ys��R�7��}J)�Vy[�`K
^-W�3�s=�S��"�ߐ��\+�4�Ҫ�\�rv1��IB�eN����c�MJ��$�bG�d���0��$���]�͎EW�2�fBJ�a{1hUɇV[=s���ך�:m�C�h���N��f��s}��N�Ŗ��K���%h=��!uʚ�xк���{�,�
ҽ�v�JA���yԺ�̃��Sp�ԅ��`�z��}���!x4-@H� �?�|�eQ@q�7�Щ4z!�΅`���d%��V�c�m0Y�L�O���DՉG��(��UD��o�T���5n�} �n񢁒wNn�9�(�/���&3Nn�')������AF�����X�T�N�-��/�N5�3����{�`o6R:d�j�'�mNW=�l+GM��x�C%��#z3�RSg�{|LÙ�Йm��;��9o���d�I�w�aݎ'Y�cgN'SLu���N�(�Xk[s��f�d��wUs�0��T�nnTf�x[�hs�'���ϤFn�]y겱gӯ��_��~�C��>΁ʫh�s�b�$m��#�#h��u{�E�64��6vE\��Δ��_!(��&Q$�y�;a�8ܹ�r���1#
	�xk��[���ΰ��	�g3��]��Ϥ�>إf�b̹��\��WW��Y����Ƶ�Wh�n�'��� 4�~���T�����8?H��-y���>�el��Z`�E��Pa��eRS��H��0έ8�$)Ⱥ��ow��z��l�ױ��s���d��"R����"l�s%�4����y��x���ޕ/�FE�Gx��:��-�#��
```

======================================================================
## 会话 351
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/9a0a9bd15d584254a7a0bd743f928b3420261211.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((��  ��" ��               ��             ��    � Z$U/�	2Ptg���;ƀ�p�:� �rV�^�϶�_d74v��Ӵɑog<�/�ض4�!E��f��[�m[�F���^:�x?ED|��
�՜kSk4�f��lN� �      GB��.ӏ&�n�>�:U'��    w��#k��|v��X��<~4�V�t�uFM�:ۚ��f�1�߃+o��<��4}uleVL�����&�5����<����i�^e��&3m��� )       ��u�\�X"��8�P N��P$�.�vIQz�!�L8����7'a��ǲ�Ҋ��$�q�>V<�5�KB����B���83�m�������i2S��Ywie��y�W��� �       s�|�    C�{6�hw�*��xi[.��H����hp:d��+l���ν&^���urj<cK�v�\�Syn��^�-E���#@�t�w��%��74���F_��Np       w�A�@ 8����K�~_eu~�VQ�H�����N��Ų��n L�"�Db��K����m�����ۚ\�`�C�X��j��h�i}�L��]�f6{����Ρ:r]�v;��z���        :�uh��I��)*���c= ���]e����z+�M�;��z���.�3���i&h��r�9bU�(R�x\uC��䩥e�]0�u�b/ј�r*��]E!�[�9;��V�o9���j2פ[�L�umO����$���� ^        ����+r]���su(���UrR��p����y�YE�Ume����Ri7���Z����f�>^xz�?Md�!�����Ƶ6���GUZ�zl�*��Lc3�6ޥ��������jbVRf��{w���P��hH       JB��P�74�"¹R���EM��.{"Hb�¹�M������1KĨU�t��*m-����N���r����L�Hq��5Eҍk�WF�|�v:�?���`W>�^H��U�o&�-�9       	]Gc��z���,~�+R\ �*\tJ���&Sm�܏�.8�%'㺱�}�4v����Zů�.���aE�Ͻ�,�Fй�-ϋ�H�V��Xd�b�A�s��oU��ʉciRo� @      #�cqm�����uQHr�زҔ�zG:24�#mNf2�R�⤻b��/����z� l�+�s����w��<�)u1������<�2�����s#F������c��O��-��*       Pr7   �:s��ވ�3�k�:	O\j�-5���9�Eu��6��=Ll�/���l�n�s���AZ5��}c����y^2�k�=���k�2#nSLj�bʲֹk�8�b �       J�F�4Ze��wIuY��|ﺻ|��ɴ�\��x��Ǌ����L�@�m:�*+���i�mR�\\�Z׼��Y��F�ˊ�kS:�eD{N|��-s,+c����󰉸��UTD��~kP��L�p �       H��ӵ�m�Ϫ,:i�O���%әћT[sڒ&��� ��9�Y�&u���rI�H�c;v�]ڜ��&�����"4�L��~c{�I�������}�°�o>�	�3{|��6�o���^B��rX�ρ�`       ���H��|d�@��Ɣ6ॶԕvY��](�y.Ӳ�i��P�J�X>i�����;՛���f��8����ź�6���SQ�o����՚�k	��4�u��l�;�����w,��%�        �N���% Dp3@��H�A�3r]`EXY�K�P)B���	�*�N�x^�W�d�`s%`����[  |��    �� /     !"10#2@ $3ABP%4��  ��oe���!�/�,	�I1���Y�C�E��bgt��>����� �B���ۂ��)�B�*��B�1��Y札�)���k�T�����q#�$�p�C��IH�a�6y3뷴�a;�F�Y9�V���y����/.�G)LE����%��.��*�)2�T��ZiX'�F�Y�kg�u�"�[셞ۄ���.�tI� �?�����)�m�`p������g!�f2_*��*��Z�Q�k��.���M�Fb�P7:t�Di�b�ڱ�5?Ӭ+��{@aj�'�̰m�PH��&�/����zP�9���g(2��d9�m��[�0uӸ�H�^o�r�j6��4�q�05ꏻPl��ŋJ�� 2��a��6{.iS��1z�e�ȕܺ[�,}6���ń���`�~&}�H�YdX[d�n�>�ӛad`��z�V8TO�Q�1p��<V�'OZ���N�l.s���?Y�4g��1Yڤ|���q��� �� �P��(��ݿ���<ls)��J���`��x� ����>��i}��
```

======================================================================
## 会话 352
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/newHead/aki/danjing.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   ��ߊ   tEXtSoftware Adobe ImageReadyq�e<  �iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmpMM:OriginalDocumentID="xmp.did:9c9e2883-1b48-594e-804a-a1779b46dff5" xmpMM:DocumentID="xmp.did:A454AA21EA6311EEA4D0D88C5FB6ADFD" xmpMM:InstanceID="xmp.iid:A454AA20EA6311EEA4D0D88C5FB6ADFD" xmp:CreatorTool="Adobe Photoshop CC 2019 (Windows)"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:f79b1cbe-cc40-e541-bb16-fa04b0f20448" stRef:documentID="adobe:docid:photoshop:cf329613-7025-d249-b64d-99479a875170"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>=�> �*IDATx��}`\Օ�7��Q�ݲ܋\�����$��ҳi�����i��$���bp��-Y�m�V�e������2-��M�c���}�����N�����@�C�U#����@&�!�LB�RC�V#"I�%	�DJ���O`����s��tJ%�9�T�X"�h"Ȥ0�T�ѹ�Mf$�}��\%m�@ SSH��rz~���G���K��5I��byv����!|q�B��,�F"4g)$�	(�
�Ys��ji�����8p�&��3N��נ��:�x_Ƙ7�=':1:1�(��@n��x*���t��ilzz����{����x��_��Cag�ahM&MMb��疚�9��d���g����y������s��Š�{*A�zft���~{ׯZ�{�ʶ�(�9�������@�E��U�A���}+h��W#�����X293.�^�>��)�Ͻz��H$��(�6�2�t��������2����k|\~|ʜN~z|�o���=F��Ӧ�����//�ٓ�H��E����C���o���=6�5�k�ʜ���x����~񺒎���i]���P�:YRU��?�o�/.�=?z���3X�z%֜��C���>{A\�.ZG�t�����'�y9�nL�z�L�084,�=<<*���ӏ�ݐ���9��x�ұ�J��8�4�(����ߕ��8D�㥵���=-]=]k�_<t�z/Hk\2����m���H�����ͭG���p㇯���1<2�ˍ�����!?7��EA�]\�?':���Ջ�֮��0������&�����t�<����3���B�͡���*��b����<s?Hi�y����P��έv+>�a�lE���I��bDEC=^ٸ�o���I���ҵ[;o.&�;�8xN���:��g��9�߲�|$��E��cpҾ/�d=�}Cػy'�V���Z,GVޖ����t�FܯZP>��c�~��ܼ�<����$)0Oc�1�7q%-L2�
F�
��P���s�����i1Q)��ߵ��U������P(dba�E\E��^x�ZP�H��ף��h����`O7|�0tȩTjf��i�v��u���=c�XRP��4WqZ����DhQ�86���C(���.o�f�kCk�@}N��	�/3V�<Ta�k~]�O��g%+Y���
������D�
G�i,笠 #�m�����Y\o���B����
C>/"~|�I�����w�^ׅUUP�K�*�qf����{��BLjݒe��y> ���{c~��֡Q����6o�����6r��0+u�>=2�W���ɤ�j�b4G#}���F�B)Xj�u-�.���,ŉQ0U���PK��ޕY�Jг�o�J�C��"ˋf2�e�Rl^��x}N��T�582�vaZMfX�DJ�7_��Z�ZJ�N̝�:��W[g��5��m��"�+)#~�4f�:��MX&�M���1�s5�qMY埛�W���+.�
�j�Az����##�"����8!�^�|[����jb�3��S&s�Os8ŦU6�f�<+Y�zVޞ��8�lB!-�~6�fWQ8�hH�}baA�G�=.�r��El�I������C��c��b%�yyFi$�1�O��'�V)QYX���>0ӏ�}Q�����>��ҿ�d����~���������B�w���ưobk�V��0/�)�\�����\�*�b��>m�`)�
߫B����9�c2k%�JV������/
����60 ��P��.d��E�J��K

>��6'w��@�16�G�ɲ���������R#*�#JJQ��P������q�U�4H���k�H% �IPYR�ͭ��Eq�ik�k�ޯ��HlF#. 0��^ǎ�I ��J��`��鉱��8`�9���w�w�AE^�>�E�0[Mh?q�hI�.���JV���w��2�4��`QE%��Fb�����&��(�	�a�]�]����Ho�<���4�r�W(��b�2/9$�t�sN퉾=F�\�V�f2	����I2�n7��Y��̅)���B�V��X8�ѡAq�`'E�s�!3
```

======================================================================
## 会话 353
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/08ed10e99c5945638bab65f9aef43e4d20261210.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��               ��              ��    ���]2�7�����O Ғٔ�gv���n՛U����%]ʻUdC����5<��=Wv�mWի[Uᶍ�!��a1��k���Z�Z3j�Z��S-�ڥ� h�=�ův=�Y��	���7�si���6A�"�؄)�ѕ��3h�[�d��L��<[�{����+�5>�ߓzڞ8e
�!R�j�>� I뇢�WQ��+��R��x��0Z +�p�������jc��md�|��{�4; F����7��+���?�¡����&
l+q��GV�%�ʹb5�I��{u�:��<�6KO�&�Y��8nP�ĭ浯P�Uk��L��}��2x�m�(��7T=o]s+H=%W�RN���]+�?q��̽?����I��ޝ NZ���3p�*`����o��������㞫���)��28F����-�_'����E�.1���s��U����R))dh���krrٵ[K
��"ꏢW�p��|6,�J<�(KH�1�BD"D�i�~onh�'��n���2�2�Y���h��@O;m��·}oD��ޗR�\�^�����9Y���ދ#ϑ�� �8fCtIF���|���Q���.n�Q��5[}��h��)A�Ţ:���-J�S闪l�Ǚx1� �/�W�����'̭�yϣy��n1�8m��;3����ai��>��w�y1>�,��!�r@'T�T��+Z1}���]ki�7�#�0��LT�8���,������(t�Dn2GgFJ�����a� �<jk��*�Ҷ&G��I�E���mca�:�ÒD�{~�Tz�7Hԓ�}<�,R�TN����5!0.��=k�ٽ&H�\]x���S��0G�MӿT绌�UEП�ɶ��sX�l�>.�g�B�F�#W�r;`_@J�u}��W��_�`ʢ�H�)�^�_mk!rI8M��˚Ad���bQ:�I�
D}YC�H͵���`R��C(��)p��+o(�/1��Z��i����N�h��F�$iH%�OS�À��?B(��:���]f�NI�7>S��R!�A+��}#��*9���.yj�/K�����X��u���b��3��m�0\�.�K���-�͜G&f� �W�(�+v4�w�+��+ϪG�S���Zޞ�i�n8矡m6�S��ԯ��E8�J{Z�@%rp�.\����=Q��/6���R�rZg}02Z���]��aFr��7(e��N6զ�%�h���&��_O�Ժx� �O0���Å��λ|p����.�LD������:j
�8�\��
W�ߖT�	Ipr��~tB��"4�faѓ��#�՝.�-����.j�.lv�c]"TU1��+Nϵ���^%e�Kw.�	��N�B��O��S��k?@Rָ���j�8�٭��ı�4�:�&΍w�隫8�3w��)px�O�g�v	�����-�`�5��P�µ�!`�,������M�fP�+,&H�a�̓ߔ5���Red���N��Ӄ}f�pF���z�$�%n���l5�f����R�l����f�:���->�S*��+0��)9Mg��5#���J܌�YH�<�	NVm�6I�����[*��fH�e��49�66A�2�i�N�q�*�M��i���%���G3�.�@K���������Yk4���j�M�:'N��N�	5�;������(=F�P*E��g^)j�c��䗽k.�֊w��tO*�b���\�;Ԝ ��T�Ǣ�gQj]��R��HH6`�u,�[k�1q���n��@����'Tә[R�r$Ŗ8��~Ɣmkq�5y��ʲ�bZ(��3Ld����v��|d��hB
��B�B��d�2��� ��
�b�(4��D��%c&E�f���iCf�@�M��Y�ڑ=�c��x.�-g;U��wd�oA��� 7x6��`��ئ���Ɯ%�[Mʫ'
釲G�7��!o>�J�v�xd�ke�"�V_�c��S1k"3[����:�Lې�-k	��%�V XG�@/�46f�o3l����R�T6����ݬ��v��i��Ny�3*ډM�?5���U0�\VoC,V�R�,���*�	��_C�����Iݪ�{Bu��@�%z�҉fa-^M��[Kd�Y��d8�.�ͥȳib��:�C$96Vo[���#t�̬�36��)#����غ"kEiʑ��jtO,���Q�L�h�]�-r�D��k*�WګO�!�v ^�tV����NQ*��2��*�Qa���6�4��St��;�2���؈X� �ԝ��'�#a�۟{A4�R&�u��t�kz�6wY�m�s�v�x�
�w�1�dV��#�lW�G�en�����e��j˾vڶX�H������%K9��ll��t4F(oҲ���{�c��]���4Y&0�0���u��ܘ��Y���f��f��a�����N<��Y����Y�9���o{s�f�fl�Å�y��^l��mf�f��9��λ�n�ޱ�o0���G#��y�aG�o6�ou���͵����� 0      !"#1234$ A0BC%@D��  �XXQG��\+��p�P������p�¸W
�\+�p��]�x�/ E��\�p�%¸W
�RC��^V�^��q��'\]8�Ķ-��,vm自r�n
��c�p���W\�p#���آ5��㉜{�z˃+�p.�����[k�>`�����p.��w\��4BWګA��P�'G�̵|�<)�G(�8�G	�2�����ɉ��C;�ݍ=sZt�\F6h�ظ��$~-n<A\|�/&(�kj�6�C�@�afvx�F��ůG�p��y���b��+�02qf\kbا�)�R�0#��H]�����E
�-�@��́ag��\������06k�*�@�6kڨ
```

======================================================================
## 会话 354
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1574392301280690176&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "26070",
      "collectionCount": 261,
      "commentCount": 114,
      "companyEventType": 2,
      "coverImages": [
        {
          "imgHeight": 1080,
          "imgWidth": 1920,
          "index": 0,
          "pointOffsetX": 0,
          "pointOffsetY": 0,
          "sourceUrl": "https://prod-alicdn-community.kurobbs.com/forum/34604e49e20b4603a983cdccfd4e4f3820261123.jpeg",
          "url": "https://prod-alicdn-community.kurobbs.com/forum/4340117c86fa4227bdedba834653b87420261123.jpg"
        }
      ],
      "createTimestamp": "1795405975000",
      "gameForumId": 10,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 0,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/jiaoliu-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/jiaoliu.svg",
        "h5Sort": 2,
        "id": 10,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "今州茶馆",
        "rangeDay": 7,
        "sort": 3
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261211/c466c6b6025b4b749cdba847911c633020261211.png",
      "id": "1574392301280690176",
      "identifyClassify": 1,
      "identifyNames": "《鸣潮》官方",
      "ipRegion": "广东",
      "isAiContent": false,
      "isCopyright": false,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "地点未知",
      "likeCount": 7803,
      "newIdentifyNames": [
        "《鸣潮》官方"
      ],
      "playCount": 1,
      "postContent": [
        {
          "contentType": 2,
          "imgHeight": 1080,
          "imgWidth": 1920,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/34604e49e20b4603a983cdccfd4e4f3820261123.jpeg"
        },
        {
          "children": [
            {
              "content": "明庭出身的音乐世家二小姐，温柔坚强、纯粹浪漫，仗剑行义。能与流息沟通的“祀声之人”。",
              "target": "",
              "type": 1
            }
          ],
          "content": "明庭出身的音乐世家二小姐，温柔坚强、纯粹浪漫，仗剑行义。能与流息沟通的“祀声之人”。",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "原今州夜归踏白，现暂代玄方城后玄骑使。清风骀荡，侠思飞扬，此身、此剑皆为守护。",
              "target": "",
              "type": 1
            }
          ],
          "content": "原今州夜归踏白，现暂代玄方城后玄骑使。清风骀荡，侠思飞扬，此身、此剑皆为守护。",
          "contentType": 1,

```

======================================================================
## 会话 355
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "49812c0a-0edd-4df2-9b62-d6fdf2d5d0fc"
}
```

======================================================================
## 会话 356
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/34604e49e20b4603a983cdccfd4e4f3820261123.jpeg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��XICC_PROFILE   HLino  mntrRGB XYZ �  	  1  acspMSFT    IEC sRGB              ��     �-HP                                                 cprt  P   3desc  �   lwtpt  �   bkpt     rXYZ     gXYZ  ,   bXYZ  @   dmnd  T   pdmdd  �   �vued  L   �view  �   $lumi  �   meas     $tech  0   rTRC  <  gTRC  <  bTRC  <  text    Copyright (c) 1998 Hewlett-Packard Company  desc       sRGB IEC61966-2.1           sRGB IEC61966-2.1                                                  XYZ       �Q    �XYZ                 XYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��desc       IEC http://www.iec.ch           IEC http://www.iec.ch                                              desc       .IEC 61966-2.1 Default RGB colour space - sRGB           .IEC 61966-2.1 Default RGB colour space - sRGB                      desc       ,Reference Viewing Condition in IEC61966-2.1           ,Reference Viewing Condition in IEC61966-2.1                          view     �� _. � ��  \�   XYZ      L	V P   W�meas                         �   sig     CRT curv           
     # ( - 2 7 ; @ E J O T Y ^ c h m r w | � � � � � � � � � � � � � � � � � � � � � � � � �%+28>ELRY`gnu|����������������&/8AKT]gqz������������ !-8COZfr~���������� -;HUcq~���������+:IXgw��������'7HYj{�������+=Oat�������2FZn�������		%	:	O	d	y	�	�	�	�	�	�

'
=
T
j
�
�
�
�
�
�"9Qi������*C\u�����&@Zt�����.Id����	%A^z����	&Ca~����1Om����&Ed����#Cc����'Ij����4Vx���&Il����Ae����@e���� Ek���*Qw���;c���*R{���Gp���@j���>i���  A l � � �!!H!u!�!�!�"'"U"�"�"�#
#8#f#�#�#�$$M$|$�$�%	%8%h%�%�%�&'&W&�&�&�''I'z'�'�((?(q(�(�))8)k)�)�**5*h*�*�++6+i+�+�,,9,n,�,�--A-v-�-�..L.�.�.�/$/Z/�/�/�050l0�0�11J1�1�1�2*2c2�2�33F33�3�4+4e4�4�55M5�5�5�676r6�6�7$7`7�7�88P8�8�99B99�9�:6:t:�:�;-;k;�;�<'<e<�<�="=a=�=�> >`>�>�?!?a?�?�@#@d@�@�A)AjA�A�B0BrB�B�C:C}C�DDGD�D�EEUE�E�F"FgF�F�G5G{G�HHKH�H�IIcI�I�J7J}J�KKSK�K�L*LrL�MMJM�M�N%NnN�O OIO�O�P'PqP�QQPQ�Q�R1R|R�SS_S�S�TBT�T�U(UuU�VV\V�V�WDW�W�X/X}X�YYiY�ZZVZ�Z�[E[�[�\5\�\�]']x]�^^l^�__a_�``W`�`�aOa�a�bIb�b�cCc�c�d@d�d�e=e�e�f=f�f�g=g�g�h?h�h�iCi�i�jHj�j�kOk�k�lWl�mm`m�nnkn�ooxo�p+p�p�q:q�q�rKr�ss]s�ttpt�u(u�u�v>v�v�wVw�xxnx�y*y�y�zFz�{{c{�|!|�|�}A}�~~b~�#��G���
�k�͂0����W�������G����r�ׇ;����i�Ή3�����d�ʋ0�����c�ʍ1�����f�Ώ6����n�֑?����z��M��� �����_�ɖ4���
�u���L���$�����h�՛B��������d�Ҟ@��������i�ءG���&����v��V�ǥ8��������n��R�ĩ7�������u��\�ЭD���-������ �u��`�ֲK�³8���%�������y��h��Y�ѹJ�º;���.���!������
�����z���p���g���_���X���Q���K���F���Aǿ�=ȼ�:ɹ�8ʷ�6˶�5̵�5͵�6ζ�7ϸ�9к�<Ѿ�?���D���I���N���U���\���d���
```

======================================================================
## 会话 357
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/9bb14c279c154838bb81377d4d88a68920261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� '*" ��             ��            ��    ���                                                                                                                                                                                               J6	U�guyA�yI�qH^P�␸�.U*�f���&�(jy������/ jy.5�6	�d'd։ti2=�L��':�m�+��vU�)3�������RZ%E�V�
Ո���yd���jR���`"����dᦩj�b�ڨ  +��F�` L    i� ʪX  L&� �F��F%Ҫ�s�ŵ��U��Q����ڶ�2���7t�+�Q�4+����Z3R�3YoV���{��|�=V�Ϯ�|3�6B�+!b�cM!�,�ӝ�+��[�=����  ڮ3FQe�@ �     �� �X &!�0'P�n��-��d�T�7�:I[U�����[m�}�Ut�f��KC�(l�c��\gWE)W&j.�9rvzΦ�^^�9ƝQ���W�����Қ�z�a8�AN5(���&�F�kN�<�=s�@  ]M�h�\�   ��   �P  ��O:���vșӊ��N%N�v�a�s�Ĭ��E�D���>�v>��Y|�p��W�������3������y/�����=i�	��^�Z�g��Umz�p��F��W"W!dT�Ys+�Y-7[D%  �/2��@     F$�4 0LP  c,���s�N-��^m`���3�\Դ��U'��ef������j��>����;3<��L�-]-��yN��Gp��qVwtbf�B���ǒ��(�EZ�B�k4���Q�fx둅���.�!j8Xҝ�65�-(  3�2&�@   $��!`  �0 `0M������w9��t��qӃL�t�-83�Js�Zct��Rk��]-g��z�'/���8�M��6�:��{8��z/��Jal%��Z�dj�6WaeUh�R�4GY���˟P0s�U{:{��3�ϥp�%Q�6�r��9t�dMZ  ��Lq�nX��QR (  @`@�)X�J�lT�C���c��t������`��_�����۳:��w:�k�5r6��_B�o>�o��8躸7\�U=7+y��LU��ܺUU���J*DBSvR��f�&)_��<ڒ�jw�����=�<���=�j�4[����%
�;�F�   Yu��7  �!H`�`�	�1�Ƥ��X����I4&܇C��ܨ�=1ͺx�o�q��z�znYx�������kS��t�=�����mԭ�岍�8fǃ�v�rN[�ǟ�mTѝ�:���㻞���f�'��N�6a�9��x���c�W�.mkdϢ�ާ�*vS���u�k'{8k�R�435{�5��  5�ظ"�p�I   h �8$���)5)�#l�.-���fJ�#^t��Ļ=6�9����W�g>���[��	��}W;=�WK������+�v��'Ah��zSx��U����FnJv՝�,�N�Tn��e�x�QMf��q@��/�iM�]��7��H��?�+>I�R|�};�=~�:y.W����@ր  ُj��(\ X 1
� 0 �rRRWn�L}e.�Η�����^��>m���G�4�d��].]�tgV��]*��m����%(�~yI=c����ǩ��ֺ/���yr�÷��v��nZ9���v,��֧X�CU���=mU��ȑ!1���`���1r���
�MK$vsagV|X�^f)�槬���O�zo�}S�}'�  ۋr�a8k    
 ���rݝQ�s�W5f:;#dܺ���������=�d�c<�����F��ut#<���������y�z�|�M˟Lq��,��N�n�s���-M;9����C�ȹ���.}6�����y�y��3�N=��^^����|�v.�z8�ǯQ̮w���ν=\�|�\��6�SMt��!Tl��V]�'BYl�%ϩ�ϣ���@�  �Ǳy0�5�    HW٫;.S�Gdl����b�۝y&��<��e��ٞ�@�X��:k�3GZ������Om�$�Fj�kX��T��̳�6Y����:������y�����/!_����t�>�x�re�g{3R�xy��>�+#\w���욀�вK׆W���,�q����<,�t��?n;,��ż�T  %����p�     F��W�n�<���d���v썓mKU\�k��;C�ϳ����>�x~�w������g����'ϭ����sw*�'��o����g_Fva�я.��WǢ�W'V�z5�B��5�]�OX���~s������cƬ�Fv9�(�Ҩ�k�u*���Ј*�R�V�T���*
```

======================================================================
## 会话 358
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/38ec1ea7471f49bab37ce3837a93bd7d20261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� $�8" ��             ��           ��    ��]s	��$JWLBF3+1���)$%�P���2̄�	�Œ!2�E����Fh�! eeJ`L�$��\��#T&c�Q#�	���	XH�2�J��	X�#,eH�#	�+I�$�Ș2V3�H���,Ĉ�a3�5�%Ŕ0	 &%Q(Dec(�����j$2��l��m��,FP�q�a2c����*&b+��0eL�!��.P,� &$�2Br1d0����1�����K!)b'+0d1��	����P�r�I�Y�`J	$@"a"X�P�PMrf�%ŖeS���\f�q��c!���W勯��E9e��aY�McŐ�Lfeqq�1����!�0g3���c2"22���VP%�F3#�b�b�dBd�3�!�3L�g�A5�ȆB"D3�"2�1L�NC�9�X�&k�\YDDJ�H�&R+5�
d1H��Z�/h�wME�t��r�ոjg�媲�e�p��GL�E'"�Q�u`֜�c,�r�3�p���I\Y5Ny��+J�,�"2Ą��0Y)]�ɒ2�q̄�&,���b�"e,2��  D�LD�R&%a I!�pD�L��	\S�Ȅ�*�SSru�3�L"��H�0�]+6�n5������oL�g��W9j���a��xd�1X1���a�T�άWs��t���HNQvs�F�3)qL�2ʰ��$%lc�$L��9Z���f�&H�F@N+�D�q��%I�"e$�(��"A��Fb#("$�����% ��Q"'I���"4������)ΰ��,�urMb�Cg{���=7�tNq�XFtٖ�4zy�yg��ye5�R������"5�U��rL*�|�4�u��H�FRW2�Ia2��He�̘NPC)���`�XE�N6A		�����#!�B2.2&c8LD��fS�!#QI���b�!$�ɊVb����1ξ��N's��a0�:���o-�caf�Bf�Z����[�����d�"ʉ��oF,՜}\�m�Lc8XI!#�1r�幄d�V�q�i2T�	��b$%$$Dd"%dL���d�)1&1���b#)�#(�$�A�1�e�(�e8�$I(�YF"J&Q#�� �2�6�QXe2�ohf1�m�Sc�Ru���]\'.����k�����bF	=_+�Z�3u��9����	w�%P�"fc��f�z���LR&S��΍�ɞ�r�'�Ş�'6:Z���HYla����v^T��]%��f3"%��r��#]6qҋ���.�����jɽ�6f�-Kbu�&V1�De��g6a��e8��!"q�4%�H��YY��c��Ͻ	�;�%c�6e�0�M6��Sf8�m��W�מm�2tt�9v&A��W����������s�t�$ H$��S��U}>}���F}n�o���Wۣ��t�tq흚��s[
j������Vi9�2���"*z�G7=�%c3�A&)��lkU7	Bd�jQLFLFS^dNglRe��������Of�g���cA�&��<R.�<�ǧ�����c8�BDL�`�jݾ~�g��]k���Fuɔ°��Wj�|v�y�زu�-Li��f{<�neV��,���џ��a\z0�k1"�d�f,L���E1f�T��<�9���x�m�gI���g9�,�L#sV�YDc�����:�ms�,��<r/��ӥ��u:1myɄ�═I�"��W���C,&c	�U�t�ӵ%[c��:f3�������kM�孹.�,2�#�+�0�Y�f��]Mnt�_��r$�9,����y�����=?G��tVS�;��g�8�=3VS&1f1	Te���1�"THՙ�A)+�F9��oϿ3����p���CW�B�nn�cYO3K�zT�;�����=�ө�0d1�r9��m�:��m�s���a!��l�����H�80��������\��c��Ծ�Kq�	��F��Uc\g5��۩�fSb��+Vs�-��M�]M�=�􈰵���sUS�(�(0���\��X+�,l��I��uR�p�N.z����k�*f&Lc9��9+d1L���(�c]��X6���"s�b�z:^>�y:9tuy�z3ӳ����É-lk�O|��ٜm��kK;k���YD�����^�����U���6��<FX�1(�CɎ9������^p����%3S����̦=�Jf�<��[-s��knS��l*�f4��Zҹ�����u��ڳV���L"I9c����!%s�Dd�0��)�r+�1��81f�#<�A�"b�c9Eb�FAl��Ő��vy)�e�ӻ�O�F�U�yG\��Y2��A��a���"g#�
��c^[w�c���)YFDFX e8ș,'"�lӷe��_����5�%�T�JY����ui�h]M�5�ܿ7C��/�_�8��W���i�TjZ�63�5#{Q��
```

======================================================================
## 会话 359
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/5efe9019ad084a688d50715d451842d820261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� 's" ��              ��           ��    ����n&��Y��cp-R��!�T�](�d�(�R9�(���"F$�UaXJ1�aY\�o}�ζc+��4���N�Y�����d��c�����|�9Ow�T����y�,�}�q��r+��M:���j�I�c�|�v,�f��9�2+6d�*�U(���q@
)7[Y�d�Bi!�	$�h������uEz�Ϧ*:<�DI��]���Ue��zN�/^rt_4��<_z��v��EJ0�K4��+��WWl��"�9.~�5`셹գ�6�d�h�l�Z��z�K��j�z��4�dV b` 	� R����;�y�0�V5l��K!��L�r�U�+�M��k׋oO��#���%%B�T�눷!U}�Z�8]|S+����&1�ɣ:��:�%G�v�khh�F&10h���xZ����ʀ   �e�]t�g��zL�.����*S5�K*%RL�k��z���+�����7��|�8��REJE2h�vSJ�rK�:Ո���13���0��ZW�,�h�j�\oO�I�����n�����`ӕe�Y�η7��VU�Y`F�2^g�|�oD0\޽<��>׭�� ky�<����חZ�w�4��k�!7���Pg�s�{���s��]"�����bZ댳�۲�[�)d%�:ƥA`$K,�xs��B�%%��$n��z�r���}(b�/F��U�.zOr��1�L�t������BQ"!'O���ߡ���:l��O�ܾg�|^u�Վ�O�蹹Zs�;eî�<��J:xu��|�99�Q�K��:�λ����'�"������+"NR-Y����j	����%/_�
��7j��fh�]���;h��k�~�gU�Y�ʉ[r�*�&k���6K;/��^���(s���ӫ��~C��>G�����}O�м5).z�h����SV�;#,g�����u��4����e �E�m�a�FbGE��D�O�Ӱ�J�Yԕs�y$�B�����R������4ΩMZ�Ւ�Y�r�Ƣ�4g�:�pbkŢ���h�2�y�F{��]z]��Q��}�����LOG�ܕ_�V�r�6_+���/�e�4�*n�� �s�)�i�� @$��D,ð�))o�UI�u0t0�s�Ȁ�)��~;�rޛ���J���Lsͽ��g���wLv����j\(��?q�̡�\�_c�+i�X�Tև7T�Oc�=<Ϛ��~��Ou�2�w�zW�9^�s�6����s:|�sݦ�
&Ȱ���[��η>O��������!N�y�Y�K�=gۗU��ڑ��;*�Yy��څ$ռ����]0�I�vm]y���%k�$��B�n^_>.�6����5�Ux���_�7�N����{{�N���'�tc~���t�W�n=�d�aW7���:�p0Uu2�|k�sqg~�>2>_����zR��[�;ɴ��Q$#�9Z4`ԶܻE(� �]���k��ʞ��%�˳�����N7%\,��Vμ�v�z�$��l�\�#\���sx���u��3��y��=/���Qey���7E��}�o���N� D�X3����x:�y%����wC��/��X5��~��G;vm��~�i�Z���]�)�<���^�j�i򍒦��h����Q ��=���w.��T��ȷW7���swԼ}9�\�wS>��6�S9�I�aF�G'��̵��:&
tp}y�������e���n1�?M�zP�<���o���Ǜ�c�Z�m��86-x���7��&�/ͫ��0��G_���W���k�ګ��� W���(�/ׁT,�9��:�W1)Y ��>�]�}xHUrIX�muy��s\�¬��۷$zck���V(��]�Ϣ���Xj��{U�;�~s�����{>%���^Z���u���p�^�k�y��u��/}q�۳�sחj�>��v-~���-rϝ��}�Q�k�>������IK��y�Ϡ�nU��,d(�E$��:4w��J�d�p���?_=:�Y���v�wC�7�>.���z�.BJ�W���v�f�2�%�����</O<�u:��}�?ʣ�������~t+=iɯ7��C��~]<�P�5�>ֻ<%޳�/?����mW�n5�Θž1��,xe��Տ}����{<�_��|���|���g��S�a,G�F��o��9�7�]pjYU�Y���K�ԥ��/X��nq*��F)rY���Wzzf���Ww�l�J焭ϱ���;~w���;z^c��ѝ�-�{�OY����k�g�&����~�����/*�0����ɰ�˖��˗/��8{� #D7��ן����������T��RVB¢��-��x2ӧϮ�5��qc��V�K���&u���w=K�κtcyΣ1ZVwZ�ێ���\��N��f{0�<c]�h[u�=F=]�#�����-���Δ'7>� ��WNM:�ݒ�g��qY��^��r����`�J��K��l�,�{�Kv`���T[��G
```

======================================================================
## 会话 360
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/fe4226a964ee4a0ea0046c847eec353020261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� '7" ��             ��           ��    �u#��'�<��R��� y���\��   �G����|�Wc���y�]��Y:����ו1*�s<��^I����=^{wh����7y�i��9���ۗA�Q�<:�7j]��uUϙ��ſR��-7�ƨ��~�8}�NU*�?ّV�g����ݟ��#����_�=\	'��ͧ��9�t�<�==O��?�}����^��v9u����h�� 6ߦ���;�r�%:���c�}o�דx�����:  ʚ�.=��/!�S�c�Pף�������a�c\oE���j     p���A�H����@t�8Y��� 
lI4�w)|� N&��7O����g��|X��-|��"�0��/O>�����ǗT�
�Ԓ�u�/w�y�����6���Ъ�[.�4��qݦ2�VI<�g�=��a��x��^g&n�m+]ӥZ�<��
�o�����y����TƾQ-���i�ܐͮ�(�%�����g���7yx�߷Ǟ�)y��rg����~��{�˛����/���-��׉�n��'=���G/�q��{��������%�-9�#\�X�9J�//,_]��u��g��Y�����k��g�Ǭ���g���FR�^t�v�"Q��]\�>gK��:5pz9��O��e�>�]�m��>�I�<�����o���&r{e��g=��ߠ2dIJ�I�%>u�����c~O���f���inl�VM8�K>����=9��>�x����y�{�����5\{u:8�'���=c����K�l�>_@���a_���1}Y�Y]�9��r��~�L����Q��OG��^��{�x�}�كf,���ߒuxz>�����8v�}'��������y}��9V�9���/]�x���OG?l��s�5_�^/nZ�Yu��/�7���ӟ��8ݸ������/_�[�>�����'ݚ�\����"���gѝT���g�K+�+�����u�θ�ķ���)y����k�D}G�z1��8o����?9���d�9�����%)j))�fy���t0pw�w2:��n_w��?���[�uz���\����^�z%m:�L�x�� ?A��j��-\lt��|��9�b��+4rڹU[8���-8�Y�+���>{��NGnNʭL�0�������A���o��~u��ϴ��us����F;=;֌\�K�����~�>8�<[]į׼�n����>�x�zc]{w�룹��^/Wl}     #�=)�|���}��}Ut��5����v���<��W��|����՚ꥷ&��B�ϯs'�����4;r�7�'s�>��.�e����^ͮo>�.�Ӯ�����Q�~���hR�Hr)2Z���|���r��[�M|��������?��^g�/�����U��˫�{��f\:��l\��/��g���u��qܗ�S������^�X��Y�r��ߪ��yQ����[p��l'����ny�����pQ���^nؼ����1�>�܋*��{�rH�h��3}����t�Ar�#/�.���>�����}7� (    ��!��?O�I�\�<�z�g���=��>@	'������Lw��ߎ-{-�g���8[��_9���?7�G��y.�?2���ߓ�����z=���y�Oۜ�5��)���XUo���%JS���9�~K���Ϧ���z�O�|���-�_K�s�\^�u�n�t�毯��(Ά�&蝂��F�S5?]��o��Ὃyr��'^n��ᎊ�r��}OZ����<���ʦ�����O�9���J�9v������_U��Җz�5Q��ze���
�}�a��|��Գ�+5�=�Ǘ|�=�?�,3���ڴg}�����z�� P    
�����|���� <IZ���Ϝ�� 4�8y��1�>�����^��y۫��%�]����ex�<�WW���p|�и^�>�g��>�9]�t��|N�����Ht䫳��z_����~����|�v}O�9���[��z����л[5�ާp�o����o��rj.�/�L�z3��lR�k���+�۷��=� ����n�z��μ3c��w�6�����Ǽ�OC2�~���7��Y�����<.Z*���'�P'6�U�ٞZ�4�/T�H�������k�K�0�7+�W�\R�~Z�m��i��g���^-�?� 4   �����ڗ��(E��Ϸ>�|���9���q�B�wf�,rm��h�-cd&��-���|�/����r}�q�v���Y�=�F�xo��\�p��O�bq����o	����.~lǳ�K��}c�{8��P��^��,��亿/���D�ۉ�я�H|��y�g��y�Utu)��Km3�8�L�����?����^7�5����^\�].w�����#d�w��U��ʈ�Y1�󏇥��g�#�/�W�9���cO����,��o&�CV5�T,��
```

======================================================================
## 会话 361
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/951a98eb112443558c3abf9fdf9e499120261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� '
j" ��            ��           ��    ��|;&�i��`��6!�( ���J�3,�-�F���.f���#Jrҽe�zB�D��s�R�a3����.^� _������<_?��6�Ht�*��栢��p��Un�권�qtd�%�:C�郙t�s���J9�瞈��V+HI@�>Y����5+M��XJ���JƠ�����N�UT���R�}`��Ϣ��9�Qǟf*����)�q�^��3X�����~m�-*Y�˩�[;�!�:KT����3��2}˸^K��<�������<�K箨�<}�O?c�NS���H�k��N��|
����!i���Z�0��Q�M`�0 ��t�t[pF�:5�n]��T�^N7#Y������.z��<��9}�=�gЋ<���S���;;zC���;��N��!�Rۊ����McH�|��u�BN~�����y6�n���i�g���������[gq��<׶�ӟ����㯑�ݍr��egO��>���b`�:�]tj���R@mXܴ�e�X��m�t9�UK4��Z �"�j]4��ۧ���=����X����g/���si���'����G>�r��s��d�*"�����zN�zE���������s���xg�>����h�K��2[O-spWGGG_Ko/�x��}�n}<��{58���<i�䨂k�[=^d�*��9[L�5R�ɕ:�2�*���G�ʨaE)F���iy��9��z���mݦn����L�GF1����[~v�_G7=㨠�F�6�b��b�8)\�ҥ[-aj��Ꞩ����C������Ǉ�/{??S����xJ��z9\�|<����_g���Z��=..}l�Y���x�6|�g��0M�-���1�&:D0jLcy"5,�2�7f+ -T\i�:Mm��W�Gf�雮�]Y���u��~?Rvy�/=*�o��u1��A"�����4��k.W��p�����������G����;���]���^���7�^OS����=Ç�X���ɽ�q���Mz8rMo�f,�UQ9�^s69J���qJ1��&���rՉ��:vK%��	�X��qK6NV�H�iϤ�trk/f������ǭ^>���������*𓛃��l��Y@�2�kIK5ͮ�zsw�3�#�)�<������X���痚�<����5��f�ϧ�q�ff=r\�U^f&�O7�Q�u�9Śe3c��B�<W/�-9e����(@���e�vK��hу;�=1�d!�P��WSE��t�
]�Ttk��Ӓ�����6k�y�ͻ!�FoZ\�K�=4��ֵ���]�nM����x�skϧ����׎Ⱦ������ִ�MN~Co@������y�.Yx7�u��{���e����NsU	X!X!��i��ܱ��V�	�TRO?���M&����NW,�'�mÕ����S7<Cz��Be�7LUM)I�@Ĵ�ʴ�έ�Մ�r�Α��tGO��=<;k5��ם#��}^�+�y��6���e{�%�3����!�p>�3���<�+��ۗ���.��1�sԉ�� �B����0�`Xܲ�e9QXb�7�=�6���������[f�Q��f��66M��IcMz&�_��y�9yN�e{vǙ��癌����D�k��㪹h�����g]�i.��\v�y]�����k>��_�ӓZE�\�x��{q�����L����\�q�{:K�^����A��=9na��s��H%T����nX�Lb!�5nY�ڎh���eV�t�EKt�F�\�YҵP�%kP�v*��u�ע�6���]kt���9w��x#����J7!N�K-�Q�f�G�]�Ν��˷���=oS����ԎH�{�18����ӣ��޻��^X�gSy�cY)g��|	��}3���I&�6x�:�`�bm�R��r�C/1NjW[�us e.�<�x����U,=(�ؗ=[:�3��u�K��OW?T��s�|�3.���B LnZ�N �C�Rޑ�k�W��e�goo����5u��κ���Ξ��:̭y2�k���O#�0��s�{5��~��B��R�)B<�^C����[�*��i��7����Q*e���\صx�:I"���.�9�X�]��_N��ժ��"4���t�R���������r͕Iä���\�6k,�iܜ;�oc��5y%s�.o,�tg~����tp�5�^Nzϩ��`z]~E��.���U��V!�˹}0����d�C�M)Nn�4ʕh1âI����ީ{k�1�D�幔�I�K�SQZf�ڰ�����^��GEq����:XR��f���Μ�i�3FE[��D��1��q޳���w���>���O�+ُ���}n~y&�/�^5���KF�Ȋp��f�țVB��U'�Z�$Шt�(�:�s6FoJ���\��S��JN����h�-%�ׄONΚ&�m1�kU4����V�e�L�u)�"��ǢQݟ6f���D�_lw��q��b�
```

======================================================================
## 会话 362
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1574392301280690176&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "hotComments": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "漂泊者，我想站在你的身旁，无论开心或悲伤，无论顺境或逆境，我都希望和你一起面对。",
                "type": 1
              }
            ],
            "content": "漂泊者，我想站在你的身旁，无论开心或悲伤，无论顺境或逆境，我都希望和你一起面对。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "children": [
              {
                "content": "如果你是那阵漂泊无定的风，那么，我想做一只随风飘游的鸟儿。",
                "type": 1
              }
            ],
            "content": "如果你是那阵漂泊无定的风，那么，我想做一只随风飘游的鸟儿。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "children": [
              {
                "content": "也许现在我的羽翼还不够丰满，也许，我还要走很长一段路，才能追上你的步伐。",
                "type": 1
              }
            ],
            "content": "也许现在我的羽翼还不够丰满，也许，我还要走很长一段路，才能追上你的步伐。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "children": [
              {
                "content": "但这份誓言不会改变，这份情感，会成为指引我的信标——",
                "type": 1
              }
            ],
            "content": "但这份誓言不会改变，这份情感，会成为指引我的信标——",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "children": [
              {
                "content": "——直到，世界的尽头。",
                "type": 1
              },
              {
                "content": "_[/点赞]",
                "target": "1786950944574107",
                "type": 2
              }
            ],
            "content": "——直到，世界的尽头。_[/点赞]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          },
          {
            "contentType": 2,
            "imgHeight": 1645,
            "imgWidth": 3840,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/ede22ebb0eee46098b11c4a62e91280a20261130.jpg"
          },
          {
            "contentType": 2,
            "imgHeight": 2160,
            "imgWidth": 3840,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/97a948df343b4ea5a26cbf19bb9637d920261130.jpg"
          },
          {
            "contentType": 2,
            "imgHeight": 4320,
            "imgWidth": 2430,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/0bee7ddb9f1b49689423e7e3b0c963f920261130.jpg"
          },
          {
            "contentType": 2,
            "imgHeight": 2160,
            "imgWidth": 3840,
            "isAbnormal": false,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/86fb5baf278549e4b33ecd6ed2c8a4de20261130.jpg"
          },
          {
            "contentType": 2,
            "img
```

======================================================================
## 会话 363
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/485ba8211cef454893a2c419965a25b720261123.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� '
" ��             ��           ��    ��#��y��5~�NT����ֆ����m�k��]���eͶp�6���V�:l����)lj��d#�_W�mkt��͓nof�n�u�:��1vO�~5u7f�Y\�J��]5^Ȭܖ^�S,���ˬ�)���-[6���ʴîsT��FS�D��R�,����X�)b�}QL�2-5�Qi��d�Sq����mq߷6��i�����ٗ�/;#��JS�ad�%jڋ�R-����Uݳ��f�Z�y:��֧U�Gj�kїG;��ݛ]S��}��`���8���
rݍs+�N�Q�,���4Qd:eΩK��`9]���ÍV���t��5�Zd��p	BVFim��W���Ӿ��-��P����#%Ĥ6�	8٨�a�s��������&�L�?;_C��X9B���Q=���jY'G4}x�:����f#���ۙ���^z�mF���\�Z�&l���$ɥ��R�$�YZ�՝F��²���e��*�U�J�MV�ܭY.wC˧V]�5}��e�-W���_��a�v��G�h�ٚ�t�T�)�Z�a-�+$/4���'=JlS�lV��>�G.��-Ҹ�v<���9Ӿ�3����{t��3�p�[m�Ӝ}�;��h��Y���Gk��spۢ����yߞv�V-[x�˾�'�n��4_�n.�jkˢ�֑���eq�����{ʎ���gЫ�V��f�e�Kr8bі�ө\�JE���~���g�V�Vp%1kVF
�-n���W�VC�{d-H�N���&����}1����8�|��Tq}o�^tzp��Fֱ,�-J�%�Q3�]v�5���r�v��lV=�7e��rܲ������9ڹ�\3K6�R���Ԯ��jwS��|7�������1,�T�Uu۹�tsEz��<v��5Yf�MWa5a,�E{Y�˫![ߤ,��-��5ǥ����{�]�[��g=�Wq�f��2�M���]q�9;=�;��;���{�]�ʬFV����$���lק6�M8��.b:ws���U��n�f����8����$��dJS����׹Lt�g�W�v�K��κ����s�[�%�n�ʵW��-�.�\�Rhe*ʢ#��(��Қ�����3�f^}�3.d$�ti��z���5:�K�c*��z���ܲ���;:\A�|��,�o���8�E;�s��eٔ_M���B�C"kDf��J؅��6J|�3GU��73���G\f-�rsP5�F�[��+�a��w�,jZ�,�5�e[�vQ�ç�3J���A����%8�W4R[r�{*�c:ָt1�����WO��`�m|=�2�S'�u��e�:�d��:��3���Yӗw�eZ]���7_V�7���>�9��ϭfvG:��I]Ѵ�V��*k�Zv'��s�vL�շ�?J���Tdݗ�2�bUjl�;�n��Lx�6._QW�t9�
�]&��;GO�'��=;�>Zj��(Է���-��p�]�)�GJ\y�V��W�:�ut���)����1���]4�S��]�a]��M�j�p�*���ΏS����yd5bwRͪ����%�F�����: ��y�Z�(t̺|�N��]���e��#���oc��9+�}�8�2�Ӎ*�-����َZ��o�\��;�>�i�f�u��չ��믟4�]US5ӦkeoN�y!u�͚%�z\�5��|�������tyKܧ�םv��f���O��McՕ�ޜ�1�ڪ�ߝgW����nNZ`t���w.���A��nxq�8۷�9�Q�6��$+�v�����6�e]VթJ��H��L�k���vg5v�p�eR�:��mZ<j�5լ�q��3���u��C�$����NoK^����<���pۿ�v����N��^��g	�O_:�;tq�Yp���Yh1��F0A��/�fZjr�y�R�JZ��KS~��Μ�1�s��tn�#��5\s}K1�κ�^�JY���ƹ��u��D*N7��+���������e��<��Jy�q��PRt������l�ٿ}���Ţ��B���7��sݮ\�c_��/���0i�꓇9�ۤ�юRt�ok�f��&�w����w3]���x��_7���]�cU��]diū9�:E�lwnu�%�x[��_7�۝v�*�����7���tz��Ji���W'Q9��ɻ�^�����}��ȳ�-�r�Q����/��
]5g���������]�v��Ԅ�^�G���ͷ'M^R��ӞVC%����B�6�˦���i������v9���*�su��5�CEQ�ײN]�k�ݿ���Bߒ��ʏ_�-���pQ͝�Y��MڊJZ=��>����6����d���.�g����g����^� ]dߕ�����+�z��:�q'Ye�_��<�1����^�z���Uͭ>/N/L"�Y�� ����;�p1�A��_�����)ݡ��W2��k}:�g=eth�>}�-b�rK��q0B�B�?I��{�O?G;�E��WX�r�[������ӻf=�N��Y�:�fٻ���
```

======================================================================
## 会话 364
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/a3952b64a72642c883b96c1d9242db7720261123.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��             ��    �@h�,Vz͹����� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx�������� {xx����	������6أp� ��� �=� ����                                                                      <O��S�s��"�o&�                                                                         <G�<�Hy������   /Ҟ�A��z2�.xE�wF�&���ل!�Z:Hm�-ᇶ��GF���������Z= ��C|g��>�y�/B<�E�<�&=��C;���C�ɏD<�G�<��S΃�L�dN��c�O:�n��4=�^�y�'Dy�1�g���#?�����G�f��-�|`C|P�D�L	1�06�:�� K~a�t� �ߞ~�Pg�>�y�h�p�� #3�[f���fw��!���$  1q�3E�x�   A��:R��OK��B����4��{㾁ͽFU[�KwF#سq�k�ѕ���.�-|�u]��Ҟ��'�z8Bt����K��c̴���te������m��*m�j3���9�F�ѕߧ���a�^а�&�����j��ӌ�I�����~c��ďb럡i|�qϮf�:2]�9Ǵ�ևΰ�T^�t�����ϵf9��%��Y�aηϿ	��?�|�W��:���;q4��Xy��6�����w8I4�^�M?�e�F:�ߍ�>�Y�7�z������/>���|,9�Ѕe��� �'��e�?p�� p  /��ߔvsʼ�:����]G>�M�})�릊g�f����y����{/S�>�<[א b* 	�� "���4�@ �%�����ϬN���\��[m+���@��BG^J���T
:� (���Ĉ �0A%6VW��TbO7p�@�o(�'s���%���|��W��7����O/�˔~����  �w��^�wI�����z��>{��Zt喑���u�Aˮ��#2��>�9.#�{D�
��P ���e�+ux�G$� �8���]���ҜY'�f�\�B��*���:� �)� * QBB� �` T Q  	� "Gȍ%��X^(�'6T[GT�����Y-�+�m��l�x���>�O/�˔~����  ��	���x˿=�pk��>�����ڇaC��y�����oٝ�;Ty��{p ���#�@/*)(* Dr�Af��r)z��꯿&��m��v�ׄ�7X�s�#;V��T�ו��˝�%x�ւ����)0 ( �	�Ŕ�p�,AI�����V!KZW\sV�sn ��ʹ?W�Ҹ�
 �J_#��%��݀��<��.Q�����  ���2:��N��f6�:��+I1&ƙ��m1��R8���r,����E5�
��A� 	q0�G$��Y��?Lo�n�Z�����'�LwI=Ƽ   @  "��ISK�[�SޜARР�� E��"�
��wh�,-�"=2=1޷���R�F譓��@	@'B��=�Ľ����p'��e�?p�� p  ���{��_�� ��A@ PK�Ej�٤�/Nd������Ҩ(4PAPD���@�[H�"Ûh3\er$���ud,�N���sk�H�6a��!�,�F$��
�R*(D��I@����h* R�PAAAD����,8"�}��мs���� @�s���I��:q���~�] 9� 2y}F\���   0M^�����^ 6� T ,�
�;r��h��W���X)&���A�.Wm�E��`� (�W�mJ[�Ȗ�f�@�
 	y�!,T� �@E`�%�=��/W9sL%I��"(4Q-�	U?SW}�X|#����pw�~W��f�����c��������p'��e�?p�� p  ����{#�D�9"� �	sOa
�I ��{��1�����AD������t ��ڬ+�k�v�����Z
K�zÉ��ؔ�<�Bs�   8w
�p�R@@���˪6��+ru󠠈��j!�E������I.H�W���(����Ǽ�|$��rQ,��>��=p>��~ُH>�O/�˔~����  �����y��b�qN�PPE�
$��0�d�z�|���pЂ�B
(4PF���}���������WQgɼ>k_+����.�GB׽4��-ox�R\�rr�r��i�9��  �
��NH+�s�K�!
��&u�Ό�N(�J�
I���S$Gͣ��x>�NsbDŐ.٠�MU��N���s��~)�x�s� d����G��   `0{�'-�8��&UP Tm�WC�*�,��gh���Z9,AH�h�D��}���r���ϧ$�9�e8I�y>�N����$�H��D  ����!@�HV^��,��  {Y1{PPH�c���Z@�ON]�4,mb��k&# z"9�q\�8�GE	1�t�Z��dtb�rRZ88�N������o@�p'��e�?p�� p  ���{�d3y�֩*1�:0�(� *�������I�;RS����j������#�*�.�R�E�s'�   ��   $�@ *�GB�   	"$���@ ��>�k��rJ.�Ͻ#~>���2�Q������8$'�k�_�(+�<�|(�\M'�h����_
```

======================================================================
## 会话 365
**请求**:
```
POST https://api.kurobbs.com/user/followUser HTTP/1.1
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
Content-Length: 66
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

followUserId=10012001&operateType=1&geeTestData=&followSource=1003
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": false,
    "isFollow": 1,
    "success": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "82ad8bcd-f903-4d1a-b839-01be08a81084"
}
```

======================================================================
## 会话 366
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394579429",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "17c610d9-57a7-4b6c-af4c-18fef5e01f55"
}
```

======================================================================
## 会话 367
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "13a6d979-dbcc-4b4c-8447-8829e075e16d"
}
```

======================================================================
## 会话 368
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/44f0ff4137ab4e2f92569c6d91a87b1920261210.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��              ��    ݓ���yE�-.�=
�U:��q�/��R�JB.�l������sL��A����&p'1��bCb�t�Ť. ��
&�&�(����N�'Aڪ�;��+���J�u��Ma&�Hk[dRc5q�F'���$zQ4� �Sf`�l.��0dD��'C����ۍ���� /E�5#���҃�؅�1�3���@ %���� `�dH:	a.��$���� kJ�R��� (śIV��זFBL"�Av�'`�5D�'#���Ley�L:� |=,L��1���:��')Z�=�TF�ze���'	��P��LJF�n���A�����b�[)䶮�9F��x:<�z_��B�tE�v��Q
$"M�LN�;��Ɉ��I$sM�
�>N�Abz��֤��c[H��A�vp��s<W���]$ɊwhBADc(� H4�_X�м�S���D6�q��y�%I3�I8�)�]M2���=�(S�1"TS�n5�bg���pKr8M����Ayj9�t���k�Q��넣xD�5Dll ��(�#8�8$ТA8�� :�.�S\T�-�FN�p �B�e�8Y*�p�p���Xx�J �
E*�9��]5�����\�#�#��y,=+��B)�k[;�ί�m�CPh@n��eQ4���+������Z�k�o���8���+�smU�����1]L6A���^'	7	J"S��BI��ɿ��nT��=���4R�,���,�*�,U�6��<�=���5�6�e�ћQ��USk	8`�<uÓ`��c�ѧ5$��F���N���(u��b�\t�bI�GB�ы�gR�iq����;I��ݬ��z�ѷ�ԇ.g&uHA�v��OFB�f�W�g+�k1��r�s��]g�s���b�WP�:eU�5Mi$ ��$����O��.-X��j�5=,k���L���#ˇ��7���60�t�S:�f��viAT��f�Q4��dkE�_K3:̐d����}ݮn�N�zNt������b�e|�-�hB�'{�����;�
M9��H4���A����w��uyK�F�d>z���sĤW���Y����u8�O��"`�@�;��1Ba+�	^ӴT^o{C�,���0��a�9p42������^�@�.���O�����g�Y��K��(�gia�tQs����p�oGѪej��`���EK���F.y= 3��aYXT�S2�����t�d���q�0'gM�h��'"J$�)�h�$��')uq�3����ˢZZ9���y�UI�v$ˉ�]2���t�얭�3���2z����lT�VE��`Z���կ�k/G7R�I��$�bh�}��{p�v$��pZ�2��e!K�� ��� )a$hi`M����,�3EJv0f�f�Aj9��,��M��i�_F�4V����|V�Fm,R��7�Q�����i�ˢ7��Ax*ss�����U��:�fp���q�cn�hu3�_U2����h\�4nʆf�6zuB�T���MY�Ȑ8j[��=*@ӥ���ˠ�Azs�֙ޚ�ë���\�Wgq�K~�|�.�;yش���T�����;�<��ҙ�7tbЀy�hAS��ft�EY��']Z���O4
B��N��S:qJs�e���~�<������Ğ��?�f�̮�����i�RBU�iG<3�[y��A5Iu�uN	�6�0��҇A��<�Usw�F���Zk���3�-8	�s�&���6bwRQ��z���;p��Yߗ�����6�����������[U;�U�eTM\zn�§"�Y*�g��ȩjd�*�f�V��;ON�Z����f�X�C�HV�J)������;�
K��R�tDϗi�k�n�n�U�s���N��o�<��9T���������<��H��{x'�k���I?��\0�W���9�Tv��\�Sh���E��0�OB�.�^�e�z���We]n����^�3�W�&�;c����b����s�{'��#�����M�lV�F�ab�����/���r)sk�Dyź��?e�_<�>�_;0{�I�8���K�d���0�t�:��CN��XrJ$���H�2e�y�ݚ̛S*(gg��s:�Z�<��VɊ�:�KZAd���ԏ�����b��.�m��.�G-��¨ٌ�fj�QI7悕���d�d�i$����e:RХ:9��"Aa�D�����$��E)��YYK;9�IeIT�R����̓%H�J�KUb4�,YJ�`I�9�I��� .     ! "#1$02A3@4B5��  ���nX��qX|G���q�� ���=�k���\��}�hLa8�����~:�&��������C��L�h^�b�=�І܊�V�=u5�$ M(�u�����#�O��O{o��m����d}1l(���A�^r��Mt&&*��&o�jF���^>�y�jg����/X)�D"�<u?�]?)��ˬ�cY�k�m��كۯ��)���j�d��m�w0p!0 "g)�� Jq��XZ�s�E�/�K��Q���f�	�zo����v>2{�-[�:�ټ�疯�%~�ۥ��$�w;�&�M���ħe��D'SFq�����l�
�40��T]�U"����5����9�M��g���Br�h�'36z��� ���C�~l�A!nf���/hzjq����;�?�U��b{�����2��%1)��>:ՠm*G_��}�_�܆�Xl)aPm/��na�����hY�yoL��*���wae~������'���\~�O27f�o��'�՛���n?���01�� �Zs�!��`'z�]H6n�/�ǔ�Q+Ynˠ��t��^JInVGlV�3?=M|5�N޾���������������O�5T�S�O�
```

======================================================================
## 会话 369
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "4024",
      "collectionCount": 24,
      "commentCount": 34,
      "createTimestamp": "1797002650000",
      "gameForumId": 12,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 1,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue.svg",
        "h5Sort": 4,
        "id": 12,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "攻略",
        "rangeDay": 42,
        "sort": 4
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
      "id": "1581089240631578624",
      "ipRegion": "广东",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "广东",
      "lastEditorTime": "2026-12-12 01:06",
      "likeCount": 2601,
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "✨前瞻兑换码：",
              "type": 1
            }
          ],
          "content": "✨前瞻兑换码：",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "NEWFEDERATION",
              "type": 1
            }
          ],
          "content": "NEWFEDERATION",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "CHAPTEROFTHEYEAR",
              "type": 1
            }
          ],
          "content": "CHAPTEROFTHEYEAR",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "MECHREADY",
              "type": 1
            }
          ],
          "content": "MECHREADY",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 4,
          "imgHeight": 30,
          "imgWidth": 345,
          "url": "https://prod-alicdn-community.kurobbs.com/postBanner/1676361604531109644.png"
        },
        {
          "children": [
         
```

======================================================================
## 会话 370
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "a407814c-fe4f-4a93-befa-a009efdc1100"
}
```

======================================================================
## 会话 371
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR        ���   	pHYs     ��   sRGB ���   gAMA  ���a   tEXtSoftware Figma���c I^IDATx��	���y~ۿߵ�nm]���l�U ��\��-�([R\m�3�3��r�29�̜$gNN��3�d<s<�$�����8�l�-�"e�"$D\� Th4���Z��������}��A��)�$@��o�����}��>�P�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*T�P�B�
*���
*�aƃR�x����#����,��k���N����7��?^�
*Tx�P) �N0��uT��x���+hU�^]U���٬�����&^Y\,>[ڄ�V��Pk�zec�����r>��`ckk�w�����f��W�*ط��X�@'�G�
*|�P) ~$1����W�d����5��++Zl����EX�Y����
u60ZG���.��^�]B�v������Eu��oa����������]{�A\+�\�叩�u��Y��2z��%��]yz�]��ra��\Uc�8��B�
�'��
?����W���r7�:z�b,v����~���ݙ�e6�Ŗэ�c|avO�������6ځ�|�|- ��3zj^_j{j�ۆ�v��y��;��k�z�jk�����`t>�ڂ���h��������f�P���D��A�k�2૫��*T�^��M*���o�	M�J�^�X<�h�I���I�ݶj>��hB-M~	o�� ��m�����p�`4�A3n�oI��Fm�L��(ǭV��G��,"3[ۃ��G��0�d�P�ʁ*����Mt�}�e{ ���$lO%Cu�����d(��J�|z�(��RS	�.���g�K}J+�k
]-h�k \�
*��Q� �� :_���U��ʽﴅ�m���s��������!���~?��?��0�X�)�(��6��bEF���谋Q��p�1u�$"���Hbf�Z+ j�+L�{:Ɏ�;ҵ�R�)�8y_yN]���M仏|�)�e*�h�K���dݳ�`0@�@���
f�nONE}%��-`:l�8�����'�����"^^�*�"�z�W�*\D�
*T����5*�%a��2\o�
�K�+Qv���>C��|#�&�U���(�^����:ձcK�PY�)��e�1���F�{1�!�I	�]��(k�5<ȁ�O]�p`Yxݘ萣�F��g�L � �(��<ƶc���a��&��ޏ���-eq%���J*���"$b؊�"�v9=%BXO��k)>�D��%��P�k�F���|X0�;���fG���@�Upz�^E
W�*T�3�R *��p"������e�����t�;�Y�{/�}���G���a�7�Q?�pGE�tfq�g�ޜ��xH�C�L`����h!BXF�$'�Fc�$-��0�<�r�j�:��#ܘk἗*D2�I� "�t>��a��]�3ϑ[s�`9d�:�ΕPQ�F�-�<G�(QKa[J��djQ�WY(����h$]���HI�f�n�dvt[4g/��E�{m��%���_~ZTøB�
T3G�7oLw�O�����E������h��0���7v�ؙav��Er8 J�Eq���Q�y[u���%�f˷}�,�>�M�X��8
��q'��e��a���I���1}$
��S�g`��1%�ET�D�?���?�[X��U�s�P����&l��+�2Ic�`}�0Op��h�,�rPa	$SLx&��B`yx��;o�<�0�H�K���Dwg�P67WN�*�B�
FT
@�7:U�$-���k@�?�&n����{�x��g�C�_K��bĦ�F���ϴm�V��~l[�g�r�Q!�8u��:��=t��֘H9��� "_�8gԢ�QBƃ��y�:c��(C��?$�J�R�z.�)G��T�rlYY��v��]��Y��A�I��i�)��4�j.y�8�È��1@��s�r a,�(���yɜfi��Ը��<u��3�+o�cqa�!�.��M�fN�<J�x��(���2��^%%�������
~ `�B����d�]�Zks�/��Γhc���9ڸI�k��7�Yw�����aS�\���nBR��i�,�Zy�"���׾=ֆ5��b�E��,���pw������R����XȲ�4���n��A�!��P�&�*Q��`�He9r�b���	O=��}d9-I�x(���c!rs��Y��8˘�3nى�x��i�,T�>�s�dY�/s6�yDҐg��#k�:{�r�A7���Sh�%�wVN������f�v�\��c
M a��N5�A\[Rc����V��]��GW�oϹZ�w�*��
*���S�B��*�����h������^�ߔ�I�U��������]Nmڥ��h��>u?3���,�͙���b�H럂�o�8	m����5ߒ��1[��'��)s@�9a�)Vmū��M� 886p�"���G0Ա\?��
```

======================================================================
## 会话 372
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "72a2caaf-53ea-4117-aee5-4babb751c3f1"
}
```

======================================================================
## 会话 373
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/product/emoji/82ea01875b264025a677b1bb8d615b7620261028.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR   �   �   ߁�   gAMA  ���a  
IiCCPsRGB IEC61966-2.1  H��SwX��>��eVB��l� "#��Y�� a�@Ņ�
V�HUĂ�
H���(�gA��Z�U\8�ܧ�}z�����������y��&��j 9R�<:��OH�ɽ�H� ���g�  �yx~t�?��o  p�.$�����P&W  � �"��R �.T� � �S�d
 �  ly|B" � ��I> ة�� آ� � �(G$@� `U�R,�� ��@".���Y�2G�� v�X�@` ��B,�  8 C� L�0ҿ�_p��H �˕͗K�3���w����!��l�Ba)f	�"���#H�L�  ����8?������f�l��Ţ�k�o">!����� N���_���p��u�k�[ �V h��]3�	�Z
�z��y8�@��P�<
�%b��0�>�3�o��~��@��z� q�@������qanv�R���B1n��#�ǅ��)��4�\,��X��P"M�y�R�D!ɕ��2���	�w ��O�N���l�~��X�v @~�-�� g42y�  ����@+ ͗��  ��\��L�  D��*�A�������aD@$�<B�
��AT�:��������18��\��p`����	A�a!:�b��"���"aH4��� �Q"��r��Bj�]H#�-r9�\@���� 2����G1���Q�u@���Ơs�t4]���k��=�����K�ut }��c��1f��a\��E`�X&�c�X5V�5cX7v��a�$���^��l���GXLXC�%�#��W	��1�'"��O�%z��xb:��XF�&�!!�%^'_�H$ɒ�N
!%�2IIkH�H-�S�>�i�L&�m������ �����O�����:ň�L	�$R��J5e?���2B���Qͩ����:�ZIm�vP/S��4u�%͛Cˤ-��Кigi�h/�t�	݃E�З�k�����w���Hb(k{��/�L�ӗ��T0�2�g��oUX*�*|���:�V�~��TUsU?�y�T�U�^V}�FU�P�	��թU��6��RwR�P�Q_��_���c���F��H�Tc���!�2e�XB�rV�,k�Mb[���Lv�v/{LSCs�f�f�f��q�Ʊ��9ٜJ�!��{--?-��j�f�~�7�zھ�b�r�����up�@�,��:m:�u	�6�Q����u��>�c�y�	������G�m��������7046�l18c�̐c�k�i������h���h��I�'�&�g�5x>f�ob�4�e�k<abi2ۤĤ��)͔k�f�Ѵ�t���,ܬج��9՜k�a�ټ�����E��J�6�ǖږ|��M����V>VyV�V׬I�\�,�m�WlPW��:�˶�����v�m���)�)�Sn�1���
���9�a�%�m����;t;|rtu�vlp���4éĩ��Wgg�s��5�K���v�Sm���n�z˕��ҵ������ܭ�m���=�}��M.��]�=�A���X�q�㝧�����/^v^Y^��O��&��0m���[��{`:>=e���>�>�z�����"�=�#~�~�~���;�������y��N`������k��5��/>B	Yr�o���c3�g,����Z�0�&L�����~o��L�̶��Gl��i��})*2�.�Q�Stqt�,֬�Y�g��񏩌�;�j�rvg�jlRlc웸�����x��E�t$	�����=��s�l�3��T�tc��ܢ����˞w<Y5Y�|8����?� BP/O�nM򄛅OE����Q���J<��V��8�;}C�h�OFu�3	OR+y���#�MVD�ެ��q�-9�����Ri��+�0�(�Of++��y�m������#�s��l�Lѣ�R�PL/�+x[[x�H�HZ�3�f���#�|���P���ظxY��"�E�#�Sw.1]R�dxi��}�h˲��P�XRU�jy��R�ҥ�C+�W4�����n��Z�ca�dU�j��[V*�_�p�����F���WN_�|�ym���J����H��n��Y��J�jA�І����_mJ�t�zj��ʹ���5a5�[̶���6��z�]�V������&�ֿ�w{��;��켵+xWk�E}�n��ݏb���~ݸGwOŞ�{�{�E��jtolܯ���	mR6�H:p囀oڛ�w�pZ*�A��'ߦ|{�P������ߙ���Hy+�:�u�-�m�=���茣�^G���~�1�cu�5�W���(=��䂓�d���N?=ԙ�y�L��k]Q]�gCϞ?t�L�_�����]�p�"�b�%�K�=�=G~p��H�[o�e���W<�t�M�;����j��s���.]�y�����n&��%���v��w
�L�]z�x�����������e�m��`�`��Y�	�����Ӈ��G�G�#F#�����dΓ᧲���~V�y�s������K�X�����Ͽ�y��r﫩�:�#���y=�����}���ǽ�(�@�P���cǧ�O�>�|��/����-G8�    cHRM  z&  ��  �   ��  u0  �`  :�  p��Q<   PLTE   ��������i[�46߿�������*'+ECF���
���:7>*L^6����"������uS��`�������]\_�{Ȅq�f[�ĳ�y�207qovvf�YQp���gfj>0lfV����VJ������ތ��LDq���*(6���&���42N!!/@@ZPPV��������㶶����3$%=&/G	1	'/
������������k���ʽ�����������������������������������������|��~����Պ�ڞŘ4��yʠLٵpݿ����հ�ڻ���o/��:��u��r��z�ćƪv�˙����л��f��o��zж��̪�ť��
```

======================================================================
## 会话 374
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/postBanner/1676361604531109644.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR     H   �pL�  qIDATx���� E�mGt� �Q�D�I^n�"                                                                                                                                   �V)��#/	   ���F   0
   �(�^m]�$I�$�( I�$I�Q�( I�$I�Q��   �O�    �   `p�                                                                                                                      �	$��R,zW     IEND�B`�
```

======================================================================
## 会话 375
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/a46f14ff8ff242e08e3f34919e80ad1120261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��                ��             ��    ��dɢQ(��Q<� -�0`d� 
M��1�a�BY���:�nL�C��\�U�ר��w���f���^�;*����{>���3u�@c�ƍ:��Wx!����7�_w�u0��*�9m+�J$��j�R��]Un}:3��sv3�*�m�gY"�e�l��ɻP�Q��!���rh� ��z��`i̡^�E�����"��"�  T @���E��&��\� n5��"�]fNm��6ԒB������sfcUˡu��r"ǧ��E�?Df�C��)��|�م����F�N�D��@�  0 i����3V�����@ Q�"PA �(�\˫�Iltr(6�>� rʦnz�8�@�rzq�i<���+Ee`P��
X%r'�/N�X��LQ��*���F�fJ�-��%������4ٓ�&��!\��zue���*2�+4ʬ�$��=�-0B��J;^HC�sjt���]`�0�2*/�MX�T���4�U�6W�D�����a7㣏c[���զւ���T�Dԗ`:Ձ-��3��B�j+�Z9�Eɺ̵5��WKI�rK�Ϣ󼬜�>��9���X1�9�#�0   5Sg���sGb�)m�.3�l�藣����$�w3B�ЕEn3C���e+n�2PCn�������}���z�qL:�9T��İԩ��j<��V�YUr���;�c�4��T� U�����p��c���2I2!M���GQ�Y�wu�S�>3�^��#M�x��Jz�ɻg�:ɛN�E����uXSI�dEWG�y}?|;�ӿ���ܳި�Q2�*��	H��Q*������R�i�Є*q(qR	HL(:��EX��BM@i�����n�����O��a	Y[l�v[R�­fk�G�0��fi7
�ދ'Qo�v��l�1�Z�ҡ��B^�5f�񲼣���5�cQU�Z㞋:��m�4�%�m�"օM�FkL��Rt���%��jZ�6���hgږ��h��kȫ��m����g�B����G�Ht�i�q��}*TB��T�a���+��#��-��4��I�4aD�̒�%$�Nʨ��.��ԗ,�i�p�`���R[�Օ,[�u�L�hR-��Vl(�����a���pئe0��dԹWK����1��^[-B���s�e�M�Q2�u���/�]mFn.w~( � d����b�ٽ}2k�u�9Z�-Jk�g�8�@�&M�a��u�/L�֣C.+:=��Z��y��Ȑ�]�j�ڔ�<��sѨ����7���8�:�-(��a�Xq�@��^�T��=3p���j�z���ƣ�s�UY靻�v9̇y��T��\V�^i�%� 1;!/2" ���2Q@�@ڈ�β��ö�� ���k�cY.�^^�1�m�2��3K�����D7��d�Û�˓q�u�o6��rHp��� y^�p�vn�?2��q-Ɨ;�:jA5���v��i��8��j�$4��]��Mb��M�,�R �v�z��骚�`�S�Կ6��$�[R5A	����:Ҝ�w�."��r�W��siW��4+e+���!�N���eָQ��y��TU�"��hY�J=%���hX1"��ͫ�D��=�JN�%���6T��̌��5��K/>�IIp�� ��!D��i31�pHVtөAw�6d�YajqQ�"Kn.3'X��_�Mǳ
t�@�!3}d�K�#M8�g���WZm�V_q�"�:�^_��w�yip;�˙�!p�N�ZI��IN����3aK-e
w'EB�=5(*���y����mK��6Ԃ�L*�N�P���MM��4��g���9SF���\љ-l�;E8hH9i���V�y~�	C�j����\r���]	���o;S����ri�q�}��s/O�d���r�d`�:o$�r�9��	舲�<�h�ǰ�Q�!l�5�TG/�5�9Vfd����7}�P�S�;�S�>�ꊡQ����o������s�<�%�ق���M�1��� �4i����h�Y!~_��y��Q�����=�F���z�*PfL4)�K��^v�+	��W�r�b�*����.���,�M���	�+���5ʛ����߭^�i��P��}�
Cz$�0�;g(���	9�������J��?L���;�M�$"��X�8�������-��agO��E��,Ew�Iu��;9C��N\E��K�)-96󱙘*�D+�g�A��Œ��0��C�J�R�+ڰ��,��>�ql�s�n��o4�ll�Q��&ͻGgVKIp�Lj���~dinW^�k:sP����ƕs률�1pIҰ��;���7u}��gR�*����eD��:*��*��.���JN�V���^;0�u�D!������E?��e+Ƒ,��RS��4J�v���)8�b8�e=6��^Z�\ǫ��-�.���g�3kϭ{3�������M�M���Rk�9�ކ�:��ގ�L���$���!���h�'����*eR��A�֙�q��ך�ʾU��Y��j2�R܆��Q�ȯ��y�t��Z����}M��L����9.)Z)��$�&v5�^��sǝ�E��V�5柷�R"��������Q�/1+Q����a]i��Z��F����)���uGg]�lǍ���vjDވ-a
��nP��Pg�m���Cl]p�dI�j�J���Ћ�����K�j��3�Q���"|�y��jNJ[Mgyg
W;$D���TH��L����mB#3&��q�9b� ��(Y]f{^}���tE\�M��rK:gY
�>Cy�o�m8޹)���S`��a����S9*uM�5�YK&�)�A,>���?E�����$fg֤�J�CD�i!��v�h��M�K�7Ԏ�q�-���2�-W��e4�6VH�8!��$�j(���C�������}R�'�jj��&�_n�!�E}KϺ�nP[�������>�Ewn&idf��m�Fn�dJ�&S�
```

======================================================================
## 会话 376
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/8b53b84a91284921b8fd21ddfa6737b220261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��              ��           ��    ��O�U@QD@QPZ��
 (���
 (��
 (���  �D@QDAT@QD@D@,K�A,DT�@D�E@�@T EV�����Z���eV9,@p�����㹍�a � ADDP<��M����8qɂ+Z��2�;}k�N���Ҝ�z'U��ȝ�N��,��u���rCۘ��XK5�QWmp�{Z�*9�                 �   �X�slDT�APK�� DT�ED, )DT!@Z��*�*��s�V�1Yrֽ7���T�EE5<�Ӣ�z��x��ʺ��oS˷QNͿG�#��/>�럽X�#�������3�xF�� �y����v2{y�n����^��Z^� ?�M�p�]e���� :�7�����Zߞ�1��MqJ����z{��q���� N@                ����  �TJDT�DT�.@@EK,@�  Z��W9��z�s���"<#l�s䱨�h�` ��y���z��h�5��g^�W���˵�9������/��&� e�X�zx(�:�R�8��.�����e�I��k���|��������'OV^���x<�L���λK�i�����q�g�                ������\����5R��� (	@" � � %   P�@�
 ���V�kծ� UEID�۔j����`  j���yU�r�cɨ	s��X�|D��a#���c�Y��b t��Ǽ�X����clꑒ"� �X�F@%           �   � EEFPR�DED,DT�R�,R�EJP � AQ QA@�UUZ���J"J�D��KTD� T?� 	:�h�#�>f������N��S�,�N�xa{��I{���{��M����z��4�b�\��3䍜��0 A@  P PE   PAAPPAATY�k�a k�H���A,�{��YI/Cet� �fjiV+5R���Ҩ])�    (���� *	J�����X"�
�
�y���ym>�ns�(              Knk�ܿ�3���!;�KsC���Lt���:hQΚ( ���
( ���
I�cy�|���.��9^����1�;>7��=x��6>�f���<�����d�����z�7���s���Z�:�����\�t���K�Ş'�<��A��N���8���BV�/�yǤKK�=��e�� DPP E@ AR� �%!+p/�֖n�7(���tK�U�����2����Ǵ���wG����������g��9����	�i�'%�W @  _N���-G^��皨�=�9�m{��{%���ޜ>ަ�z�W���\�n�ܗ���n�S��>�l県3� �yN�����S�dF	���&���&��Q��W����k�K:$�Q:��)]�f��^������3T�u�)7����@ �A@P�BEA�����G6���n��
���gG?G����r�ɺr=�!�<�Ӽ��E�Ƚ@���.���}�� ��U�c��Ӝ^�f����W {o�ƚ�L�k7=#���s��ν��I$K= �Ⱦ���|���g7���t��2���n&�<䉱���j��9z*h���t�5|`sq� ;�[����]�  EK�6�䱈�j9,j9,h����� (�( ���( �������)*A��%��1yD�S�����ɹ�ۇ��d�;,�3����g�ء�Ê�7�:?R���ۏ<���93�������~�� ?�Ir��{��ko/�/\uv3�v�Yc����Ӷ�MK���ܴl�;I��>�昵6i�V޾�<�xX�����\.���ުc����jp��|�a��?#�~���	n�{��S�p􂜺�����snZ�6�R�,DT�QT�EE�T'R�r�T��*uAʝP���ʝPr�T'*�Hr�R/,u*r�ԑ�/P�˯N�.�A/.ަ����>=;'$��/H��j����`v�g&�'L7��c :�V0��T-��a�q���CO�ˍ  b�}�}1��7w��z?W�֟�����'�Գ���������3�����;�ױ��3�Ǡ���:��2�_��t<�Gq��&e��msޖN��.������.3�='�������[�_�����bzfo�%c	�ՙ��2�4��G��Q�,��M>�w���3����/��4���c���c�a�_U�O��u�����(�B�ų�mĻ�yד����~��>�����/��*��x��v�U�w�nQ��siګ׎��N�=н���(���<�����Ǔ��	H��x���5�_��;M�8|�}<C�h|�ߤk;��@�Cֳ8;,��   /t�u��V�K٦�O2������Υ��8���O�����!���w/����&ux5���O6Q��۹�����F_9��s"�[s$k[��݋����k��z�3�  ���\��7�P�	�7���ߏC�Mx�z�/�h�u��o�S~t�Q�zyͼM���"��������*7'�ã�_E��2�����ٳ��7�<�����]��=̝��hGחW�y-�}3{LY7�C��>c:�6*�t���ת���?j��fuƝ�ֻ�xϿ��~���HOm����N\a�v]�s�a�k��(��!U���]�@�   7L9<_F������G���y2�pKk��� a�n����1�s|�{�89������O3������?�顽�8�^_�J�)m�u<�mv�{��_?������i�έ�߳[���{L]�: �           �-��O�������-�t�ב�-
```

======================================================================
## 会话 377
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/368aeec1fc3740faba7ea60568752ada20261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��              ��           ��    ��y��>��zx����x'�����>��z���x1��m�u���zy���x3��zx/���@x��	��zx����������zx� x�����凇�x\��{�y�xX��A�{����ϧ���ϫ׼�/����זx
u4ߕӹOι�<� ����OOT7����!�;jQ�̯3���@,ϙ�%��x�_:m���u?z�ljK��YΏAu�{lel�b�:�d�u�]'~g��=#7��-x�Om�R�jW0>�r�7w\�9S��:@����{� �         x @ zYϝsg�{�χ���'�g�y�{��� W��������s����^{�{�>�s�=��s�^'��Xy�y���J�oia�Xw��O��]x"�:K��Lk�_���3o��rż�V��Oo%�>_8λI��]nV����gvo�������콹wD���7�%���&ݼ�3�d��M���̈��|��ʙ����m�����?6���ߟ�>|�^�4�*T�/��@         ��^������s��g�����a� ��a�!�P  �����{/]q��~��ts�y�`�*yr�זs�^\�{���y���z�条�Ҽ�h��v��ԯ$�{�RN"�{<�nT����y�].�S�wKFե��rӇ�ւ����[������4�w��^�-���JcDV�욖� 3זZb��&�g8_&!��ƫ'˪�c�         ��y�g�z\���y�!ϾXs�xρ���x '��   {�����׼��߼�4 ���s�7>s�Ǟ{� (��q�M�\� Α��u8�qX%��p���U��5S��('�p��ϝ����N��!V����@\���9I~�z�K��D��5�Z��V� �       
 =<��|=+�=�=��<��<��,���|���,<������(��  |@=<=��	}��W�y�:�<�^���<<�<<����,��� ���        �@            @  =  ����  ����<�=����<=@��F|=�z���=������ː<��|C��� <=,��,���     =_@:��_O�+�=�<���=|<=	P<��  3�U��T������2�o^P���2��Ђ�PH�6���i�RP^Z�Ϊe���qm�ơE����<=C����<=C����<=C����<=C����<=����OC��8뛞y�s������<�<�@
 < <����� @     =<�`O=�� ��,��< 8�Q� ��G�{���R����Cx             iX@���������"6k;���#5����}*�^v�������<=C����<=C����<=���.�D���L���xS�c�{�X��˞|��<��|��� <��  �|@ ����  =<= 	@��� =à��8;�9�l�R�<����,G���ͦ�h�8X�Ph�����y���q�
�xN��4hv�Op���k��4܃7 �E�   =P��U���� �P��ў��B?�FHI�縶02_P��k2� n�3��j�j�Z�b�1q�y���2��m�Ѭ�*�Ł�������.=�j�R��|�� �����z�\��.8�.y�,�μ����OC�:�<=�D��<=�| ���<=@@��=��I|:��΃�i�q�o!������{���,�xQ���ϥsl�K
��:�3�t��u�m)nXa��2 ���@Y��q��]��øgr'�~   �`/�y9��{����$S��vu�p�EC����/��JE�+�G )z�����[��t¿�5$=��}�����'�_�i�W��ǡ=���ҙ�TBܮz��Mf�&�cY��Λ�˙y�E�Q��� ��n��S�K�<��΋�OC��<=C����<=C�@ ���SЏ}��==��|obh��N|yߖsﾜ��d����Y�v�F듷�v�t
yv�qf5��P���ld��(c�s:8���&����M�4����|Q9|��0v���U�k(O�-�*�K�dgᮾ/eVJ������2�)�Z�̼o�p�(  �����3��0��ܦ��a#�q7|�x�y��-9�@3��F1��Ҩu:�˶3J���7�rLޑLVf���6yͲeg�t�6�����_<L���^mL�8A���9�u�χ��������xzzzy�짧�r�R��W�$q;�'����'�!g=<��lի'^p;p�,��[!T��a9��3c��	Cm��"&O1lm5:�	�X1��Q����ƟC�2w� =��ݾ�o��Y��y�w�앒�R�v���,~\�{�>�b��xT��M��RR.P �]��h7�6O٩�{�:�ŝ��%�)��H�ޝ7Y^�	v��]g�ާ��ݯ��\��v�yI^��7���|g�Sr��r�tMǪ^��c?y' �޷�R�R������AF�]M�-t摙s�DLT|�n�@��!O����9:#á|��e�.����_J9�X��xr�^?y<� ����去b�ʎo8     ��$+���      {礅��5��� �����*�\�% מ�����r��	�8��4�B�׭y�
�	,!9qΏS�w�,��H+�HL�	YVy��ݖ��%J[��(���TO ]��D�}*%�I�4�N����Z&zU��Pԟx��^�{���v��+��Q�*�� O?=)�u�Ekj���d�(ӄ�u6�u��O�Ic�>�He�5��ѐ��=h%Ť�d��w�L�O�ILk��]t����&K����׺���YOO/��v�׍&�p�4�I
```

======================================================================
## 会话 378
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 7F 16 3A 9A B8 E6 E1 55 26 23 BA 08 BC 57 00 E5 BD 70 F4 31 4C 38 94 DA A9 0C DC 96 8F F9 14 39
"Time": 2051/12/30 5:28:31
SessionID: 1E 2B 00 00 6D 85 ED 31 D8 40 C6 53 12 67 69 0C 0B 6B 50 02 6A 0B F2 04 30 F5 26 EF C3 12 2F 02
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 379
**请求**:
```
CONNECT prod-alicdn-community.kurobbs.com:443 HTTP/1.1
Host: prod-alicdn-community.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 0A 09 13 7A 6D 11 D8 10 59 D3 BE 74 35 B9 17 56 4F 3E E7 D3 2F 82 D0 39 93 BC 43 7B 6F 13 45 02
"Time": 2034/11/25 19:44:10
SessionID: 1E 2B 00 00 6D 85 ED 31 D8 40 C6 53 12 67 69 0C 0B 6B 50 02 6A 0B F2 04 30 F5 26 EF C3 12 2F 02
Extensions: 
	server_name	prod-alicdn-community.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes128 128bits
Hash Algorithm: Sha256 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 380
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/c84fa7f0a6d2490ab06941d19ad591fd20261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��              ��              ��    ��7���2L��!�d'L��ܸ��$ȇI�d�	2!�L��A�3�t�4��"]2L�鐒NRI�鐝2L�� t��� t�2L�� vHd��@�$��ɚd��L��٦gf�$&I�I0��bL�� I�����IE�'���M�&i��2�J�������I4�@�0:d'L�U%�ܝl�1עgY�),�c��zp�8�)]TK�Gy���v��&�lkG��_y��}� K�`]f�+��2RbrЊ�����O�<�\d�\>Q��J8��'�s��̪=�Q�ˏ��N4�Ie	;��JI�@�@�@�@�@�@�@�@� I&$�H:j-(���哰&L�2M2H��L�$�4�@�!$����$:H�㒋���7�<ӼXc��ZL&N�&t΁���N��WC�t7�o���U�����O�
�}^~�c��9��r����y;rtY��q5:�+-{.�(ݹ�����v�������l��u�~��s�w�[p�m�=��{7�˯eR7G����\do��cz.]#��>�7��>�>I��7�xC�.+cd���HHHHHHHH;1��)&	&CvHI�1���3�L�9I0&vi2BI0&vi2BL�HI$	$��\rL��P���^iE٦i��63�ԙ����S�I$�T�7j�î���4��lT�O8˯�d���;4�;Ǳ�s�qw�k-;Xq�]�]��'��H�u�5s��?;h���a�&�kE�\t1�+��G�Ez'% �[��J]{y�u9|�*��b`�61��WO3-lIFi$	$	$	$	$	$	$	$����LΜ���ga(�4���$��Lē	$�$�HL�1$��`I&'d���@��9<^\�2T�CvvM2M4^.Z.���$�$�j$��T&�;ޜ���2x҃ޅM�&в�D�j�ni+���Mɐ�ĥ�+�{T�*�H��fF)��$���#U�FR
��r�N�)j�<nR�I��$�$�$�HHI�$	�3�,�1�Й���&���fvi�Bfvi3�I��3��;13�$�I$���pd��Mݜn�tJp��L�ə��3�ɚL�&I4��H5R\��$	$	$	$	)Q��%nM�}��Kf��E��@�@�@�@�@�@�@�@��$�$�&t	$	�:@�@�@��2t�:@��2t�'@��:%���e,�)�4�3��13��$�d�$���L�I4��HI$	$	$	$�M�A'�M� vL�g`L�&I4��2vN�U%�ؓ�5�ݍw��^�v��UGs_�z�p[5� ՖB���i<JGr�*w.	Mwy�Ɯ��2o�]l���e��k�d�:N���d�:N���d�:N���d�:N���d�l�'Bd�;BQs�5�2M&L�I�I�&HI$ĒIga2vbI	$�$�$�$�$�ΐ�N��gBd�	$��d�$	BZ�L�������@��$��@�@�@�@�@�@�@�@�@�@�@�@�An���'�K�y��$mx�E�c��b�lٮ-t�ʲ��M2t�'@��2t�'@��&�WY:�@��/=x.��I���:N���FB��j ��b�f�����L��$���HI����@��3�	$	'N�$�I;�BN��H ��
l(���hz�&t哠躮[����G ~�.���}0@�1�����n�����;����ϣ|�<߻佈9�wT:7� ��8�C"=� P�}���@HHHH/���aW��K�j�!x:�5���qL�>��3�u�
k�\=�vVqk�)Zź�hfs��ê���3RY��xn�>Mɏ'�B�d�&vc&���gi3��������ME:i0�;1$���2t��'`I82t�'@�CI N�	�Ɠ��I��H!E�\A��I��2��庞n�0r���=G˽�1xo@<.�]<���7��_���YZ��=[�}t3��SD(;?D<w����C�Я������q=�	$	$	$	'�h���޼�a!G� %����˰L���y=��6���-`����3�NW���t��vA\���9��u��;:8<�?D�2�=�﹵���fc�`�*��rxg������=�1�jC��E��|8�� ��r[���q�q�"�	��d�:N���d����:CN��Ɲ:m��i�l�]�"���yn���������A�}��/.�y��v!�@x'^վ'�a��������z�s����jٟ��?�����{�`x�7���$�$�$�Y����Y�~o�T�,���b�g��ɫ0�����f\�?�>mS�p�by�÷.� ���~
ܴ����?���F� 1��W�yμ��}�w��G���v«��K<�:Y���(-q��"�Kw$W3 #���o�=G�1��"�p�,^ڍ�ިۋ�QB9���g&r��2t&N���d�:t�Ν4�ƣeI�M�g-�r�L�fa:������n�(r��R��|$O1I4$K5��@�A�W>�h� ��>����@`iIup]����M��u��typ�����Ϗ������H{b��������-$�5��u�-�3�͑v��w����=[�K"�盕X:ܕ��� I˷f�o�"���^9ѵ����"է.�\�SK!]��bV�+��������z2L�ga�4�bU���;�����d�t�,� ot�8�����K3���L��� ��C)!���aH8�^�O_g=�~��� H�7�j�&Mu=G/�su�#�?O"IH�tzA�.�J��ۺ�w)v�s�.���˲�qk�A�.�40bII�9A��N�{�_@oB��*���k�����5�u�_;��7_ֽW��C�h�=�[�e�\�+��_K������ҫG�X���^s�x�lC��>��e�5|κe�Ue�
```

======================================================================
## 会话 381
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              }
            ],
            "content": "_[/喜欢]_[/喜欢]_[/喜欢]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581089462799667200",
        "commentTime": "12-11",
        "floor": 1,
        "ipRegion": "安徽",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 14,
        "replyCount": 5,
        "replyVos": [
          {
            "createTime": 1797002729000,
            "hasBlock": false,
            "ipRegion": "广东",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 1,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                "children": [
                  {
                    "content": "好快",
                    "type": 1
                  },
                  {
                    "content": "_[/抖]",
                    "target": "1796612920027113",
                    "type": 2
                  }
                ],
                "content": "好快_[/抖]",
                "contentType": 1,
                "imgHeight": 0,
                "imgWidth": 0
              }
            ],
            "replyContentStr": "好快_[/抖]",
            "replyId": "1581089575238213632",
            "replyTime": "12-11",
            "reviewStatus": 1,
            "toUserId": "31848352",
            "toUserName": "拾七七呀",
            "userHeadCode": "159",
            "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
            "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
            "userId": "18**23",
            "userLevel": 0,
            "userName": "西**莉"
          },
          {
            "createTime": 1797002769000,
            "hasBlock": false,
            "ipRegion": "安徽",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 0,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                
```

======================================================================
## 会话 382
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/2feedbcce79b495482bd17a1aeb52c8c20261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��              ��             ��    ������:p:p:pON���;����
t:��
t��H�H9اNu q=8+Ӂӂzp@X#�t�t�t�t�w���ӁӁӁӁ� ��� 90p���P�����9�Lp90���� ާ�N��*�{ާ�=B�1�Q��E�����I�8� p�ӂ:p-@��:\Δ�W]�fu7��� i�+�j������p�J�g�깍�tn[�V����$��;����j�>��Hi\����Cڕ�?H�z�U�]')�E����'%5���VN�Rz2���FN�P���]'x��           � �&�&c��&�;��ɩ���9�L�& ��9.���:ާ�P�����z�v��S�GQ5JW��<Wü�9��::�Nn�C���]�?_�Z����,z}2/*����q�5�Sq�_W~�Nܚ*�8���yYk��UMۙq��o]��&��?��%�5�'s����hj6ܜ�c	|.��ˮ�f7G�c��c)�~��r�n�}>nz.�>}~|��o��}|�W��+�         ��\;�@ࣂ{�AÒ�;ɯ9�Lp95���`� ;Ƀ���   Nz��G;�!Qe�=��������ɫb�0�+�T����P9�K�6�����ش)Ԕz;9�[F�6+�g���gQ���y��|6=�ZmQ�����nZ&LL:�zY�q��v>v{C@��3pf��X�RB�/h�'0-�Ȍ�y>�ѯ�̘����6�i4o.)����fZ�3          ���I�s��8��x�=����c�Mx�@��8� �#� w����J���WԪ, ��8OS5�{�S��&  �n�%��P
ٕu6�u��<BڛH���<�ɩ���,6�!���~�*(6�:�$��8�`|��H��ĩC\�mJ"[q�Z��^��D�       � sAA5�/n-LI.���cM1O͂Q��V�᮵r�PZ��j̱�}����W'͍b(y�ͤ�T#���`�v��4�
sf��q;L�Y��E�Y���'����v�8CsTf��bc��˽T��y�ȍ�p� �~� ��sF��矹�G|�	����bk����q���{�"w}��;���Qk��v��k����#`�_$\�V퀐�@  t �t   �����@�@��������,�E��������s\����<��sA��ퟙ����П_�� V�v8Ͷ
��ƛ[1�U�!㶾��L�v�������}�-ea�^U��smIYm��FE��Ĝ���$ާ�*	@�d�Ǟ���V�7~Q�fc��c1�U&!A�wY��b4S��t�s�/ü8t-@��V�-g�33���              u�����X9xw� ��s�$-=��7)�6a�, ��::::::::�)�y|�7s���+����V��B�lQ�������+ӣM���Vy�_ڴ<���SVfG�D;˧��^����,w���ch�`��"�i��^Lb��f]N�D��E��&�Z4䓫�#�O"V��: "aђW�r�ʲ��ߛ(;a\{�	=	�w�*7p @ў8Z��-�g��}���9K핦��<��� ��Z���%2������~��ٻc^Ͳ�/�e�FR[����� 0=�nӈY�1���X4�{�1�3q��k�������a0 nr���?W$�2���:��_i�7�����M>b�$Ɖ1fޞyCC��zߒ�Mwq��-�����Y���M��m��i���f;���+y;�9��c=��H�^�M�<�Au�Hz�m�����[zeLLj���s5����J���k|��<�,Т�@�@�!<Rf�Z��5���9;�����ϓ����������|�k=V&Lw��g��Y�j]�j|��;��}
�����[)��W���$o�-�c�d2��LX��fS���}�#̹�M�|��֩�r���+:~�+��i� ���g�C��A2��YLaw23��Ž����ѧ�i�@��-��s�e���0I���)�,9_ɢ8�I<W&'��T΄�BJX��ݏ�TPG���~?xK������p�� �݆
� %ʫ�l�7ؐ��\9�v%��Ӂ�:rwI���۟&�l�;½���G�ۓ���-������<�o�(�WQ�T�T7L�fz��Hn�KjB��t��}���¾�Ev��e�6{���dx���U<K�9R�\n{ѫ�LZ���5��4�T����.i�"�{���5�r�.��&��ne�2^7�|7Y}��}>Lz�i�����yy鍧��謞�����5�3�S�iZ�ŉ��}(k��V��&ɪN���p�p�p�p�p�s� ��A'B�:��bx�G�m��L���a=�D����T���&�         jr�{D �a*�7�,�@ =-�V��~S�k�j���ƾu��&=�}y�{M�S�g�{X�dk�gWͶ�vb?��ݱU�Y�������[QV8�2��]�6SP����?A��A      ���D�n�MCW�Ny�0�J.܉�Ȟ�-䱽�og�؋x���|Y�j��AO�s�!C�c(�&)��=�4;�69ɄuB���UJ^�R�����A���rL[����ӢCNt��:�pɁ� :4i/�==r����,������P�៣C���#������Xy���(��  [��� gA�����V:�e�Lt�j�n�~KzAܺ%΃|�~?����jĜ�h|�q�۔�ɍ��Y�Ѡz
�Z�}
�[�n���)֯��γnS�>�                     :�4��b�[<Ơ�c��H��D�A>Dϱ�-�h�6�|x��>Fלּ�3�i�fӡ|���i��By��9lC�ƤN�3k�Z��"5�Q���_�  �
```

======================================================================
## 会话 383
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/90a49361426d459183cbf5e2652945d620261211.png?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �1" ��              ��           ��    ��O�U@QDUE[j� �

�
� ��9��
"�� ʈ
 � �+@"(�(���
 **�(���
 * 
 (�� 	`�X�� ��b"�� %�"*� �*�E5U�ՕU�*��b�$t�v��h��� �
 � j���
lޘ�gm�9�n���pMy�(�,e{�#��<7i��|��8�G��_�b�G�J;�^��Y��q>��I��.�#���o'�o��'W��/Q����W8*I�M��7�ˏ��O0@�Um�� �            @ "�5�.PT�@� ,Q K  JQUPV��jʪ���\�U�V\��M��D,AAAO7��y�}{~?��!������S/�����}�9��y~�6Oo'E�����k�^ˠʻ���8��7�zr������/nO�:� ?����5�ȫv�%=M�������|�G��1ߟ���^^�������^��?_���������2�1x�p�          "� ��8AU�.Q,@K�R� @EK(  DV��E��c���\�j����"\�9,j9.Z*X  �oi���zo�>GJ�G����u����!W�ɧ��^�<�����k�r�ڳ���y�M��K��f�U�A���ƿ;-~z�������zW�H����u����� z�����zy��:��b��g�cn�y\=<�]d�         T�K�@TQ�X5R��(@� D� 
@QU���z��@
��(�b5[r�T�,  @<�я*��\�gP�[�ŜHf	Q�Cub�>�a�2�X�m�#u2I	�}U�YGL�D2SZ(�q�W,b���s��uH��X�5�+f� �       
 PDTe)DDTA�EK,@R�,PQT�  T	UQUU�{4�$�DJK��ED@,AP 5@��@   	u��x�K�@�Ï^�9�U㎺��٭��B�      
   "� "�(   ��
�"���
( �"������\۔EmȂX � %��� )b   �      �*�9ZJ��������( � ����D����0�]9vL�N��,�3Y�X     	.g�����ox��}vUm���ݝ�G`��62��PAAPAAPAA��TQPAPF9�-k��h�`�XX P �*"
� �     (�
��� � *X�� d�%nO�7�k��g���UƝ.9H:S�:`�M<�.�;�80pӮ�@��    hCw_�#�w,�s[��:��������3�D�c����:8W�l����l�*v)sǝަ�y�ՎN��*o�Y�����p��؂�
( ����H�a�{u�K����EAKT E@  � A  P ��P�QPp0p0z#Qͱ�,[�)r��Eb	���nG��}��Ҽ����t�.��8��>w�,��]p�<�����ͼ{$�>{ޙ>Iմ�Nfv�^=v��E��    ,V��WY��ToX�sӌ��
�9y�C���<x���� /�F�5�tֱ��,�٣zABZ�u�[�{���o��p��϶��w����_`     ��5�m�Q�c�r�rX�rX�K("9J QPAP@PAA  EPRT�#��KSxb�"�%�,y=ڜ�]��<Ϥy����aW��8�W��D��v�����f�QFV�6.����g���~���gY1<{�|x     $��^��_ۏIR���X���q�຾S���G���'_���N�����Fv��,���j�垾jm�wo����>Q9���<� �3��N�����1�p�v��*�Xj=Ǆi*$)a�Y.j�Q+��H�Tf4�,�r\�Q�PAAPE  PQBQTQeF�{#��ӛ�cUTh���+��{4����xz�T�-���2SԸ�ꇰt~!L����=�ĪP=;����ꖼ9Og�۹��>u�T=G��;��`     x�����~��k��E7��K;�{u"^]�e:it�^�㺶ɽ�����T��Ϸ��?�+���I@�j�_kJ��S��9�������dj��ʂ�#�AE�V��(�Һ7��U��r1�V'�9%�4�2�Cg���Hf��f�K�g�j�e�3X�"TH��+�j��*�i��i�.^���_:��.�Y��¨�p�C���_f�#�r>�    LBiY1���jT+
�      ���vr]������C�խ�k	�N@�	@F��z6�K�>�"�|�ݾ��z�}=nC����:�G_�Z���o(�c����I\R�蹼u���fN�j��"=�G��F��\�H�"���1 G#���ui�8���z6foa����j���d��zl^_���8u��)2��stF+s�F7:�Z�y�""�#i5��×\������I�ɿ]m�/Z�M"�Mq,�g�Ǔۡ���~.]����	��U�@�R`,nen�dn�b�M��"ڤ��;;�z��1�G�����s�M/r%WY>�T��2�3�Ph  <γ[���*Z�y�Hs�K���l�կM�0S:u��1Rd =��}vie�o�s��9�v�1�����O_�V��1��r��s��$B4zJ��5Ζ�a�k1z?+�\zB�+y�iYښ�tt���Q�9���;_+��X���U#�Z��fE��K����]�6=�{NK���mֱ?��mH�����3}ahw�����ҹ/��稚�u���L���wcr��bb��)�&1gi���&K��a)�b�v�x�t5�V���t��s̳�[�z�/;5��/�����1�n�v��Q�W9v�A_�@ L����b=
```

======================================================================
## 会话 384
**请求**:
```
POST https://api.kurobbs.com/user/followUser HTTP/1.1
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
Content-Length: 66
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

followUserId=18800123&operateType=1&geeTestData=&followSource=1003
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": false,
    "isFollow": 1,
    "success": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "1d4c7645-3984-457b-a404-a1274b6a065a"
}
```

======================================================================
## 会话 385
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394642165",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "3fbc9af1-fa55-46bc-bce5-848680c51941"
}
```

======================================================================
## 会话 386
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "eb0ca1ba-07f8-49b9-be97-68d0a646f6da"
}
```

======================================================================
## 会话 387
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "3418d627-1d72-4825-bae9-75bab8c9500e"
}
```

======================================================================
## 会话 388
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/7102420bea7d4d2da5b8085ec27b6e3020261210.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� ��" ��              ��             ��    ���?tqm��	�
s"*uce�v�4�dl]D�jEH��v9�-��m���ҝW��z���'<��=EW�������s�Y���NWEJӫ��
�8)�2��2��V���N�G�؁�Se�V-�{�k�/�]����#esSe��,���o�U�"a�"�+?E��{�iD�2��S�x���x[#5kT�d�G.�7��U�v����/d�UmCB��#.����H���V�I�RKf��)��;$�=��Y�ypR��T��5�9[]���т_8�Ӝ���9:�j}:M8��bvf|n�9A�f�N�X9
m��n��0ֺ�q��ՠ�!���Ⴒ�YI�a:����U�&�ft���x�E��ݦ4��Aiĝ���Ǣ�A��Xf�����.�H�Z)�ڒ[e�0Y�yHrx�:�u9������G��i],��i>U��aUЃ�yt7�J��W6�I.TߒCV��#0vU)�҄�Nu>ֽO���X�35��6�b�D-���j���,֑B�ўֳ�:
mL��l��\-Z1P��*빮���<�*�8t8:�����c
��ӝ��kGC'h���N��Ap�e܌l�5�jȷhÓ��I�i;Y�t�fM���?�
�"Ҽ�^t6t_��Ѭ�l�V����).9���h�4֍���}y�$�k�eJL�x�`ь��H��G#N��3dC��`Cm�]�~m�I ��<a��!�h���>)ԶiE�0m����.N�2�-4͝��=,@�@�N�獶�f[M�YuWak��ŕY�:.
�y��L�*�MS���Ǔ�W޼z;9o�'�@��_��oo�<ݠ.W��ð���^zo9ԐD���dKJ/��0�ʨ�W�.���y����X��]���po��wn�(ks�(�9��h3N��&�0m��C�Ϊ���9��;M8m4�_>6�:��U}b-�L�ƶe�ʺ^65�Z�9�W��О1,��3�[���[���"�O@M�W��:�R��\U`Ȣ����l�����t��x�ӕn�u��8<'F��[�+�u6۝�(9�}2�7[�p^2�ؽ�;���М�.f����&�����mփ�P����	�"cB޹VI��09h���!ôj�t�y<�u˓���I/Es�� ����׎
q9���:��j�UU|�Z�����_K��R: �%IΛei�\�$�YEЎ�FZ�Τ������^��M�Y̅c���VU�)�w锫j`ʪs�HK�A���ە����Ma�k�u��,{x=ɫ��#Dc-�2'a+2�݆[�G5�6����N�A�k@_s�&��Kr��VC��wm�F�E].��H��Kgn���"������(̼�yx��՛��Y��YZ!
YG�l�]~��u����H����r���+&0n}\���O"�����6v�'�D�p��rQ_;~�gptnⶭ�6Z���6����G�v�y��&ڗG�prj̢��1tc��v���3�Lȏ��K����N�gS�����Y�L#�G;���o_Ӷ-]A��hsv5���1M3�O\�^�s �V� �2�iJ#�F\�$�	�����\!:��z&���g/H�[D�X�����_N��E�:���Y_��|����:�7w��N���lr<~ŖݯUP~s���	y�hސj��J�4�[Z�u�o(�X��������z~rǟc�~����PM�\565en����/-����J��k(5s�Q�fYLYx��[+Q��	� B*շ/?gCw/�p�e1��ՙ�Q��ץ��cW�㇖VkNg��BI�� ��V�#J�&*��Up�����%,�Ʀ���8��W'���JOXڵ���'l�ǝMDHd�M����9=�,�3�'�4/���%��������=?��@���G�p�����EEï�Å���%]ܞ���>���M�l��$���S�/jX�R������`�Q[Jػ��_Q5}�qRdd^-��G����QMaglT�0��h%Wxq��W����ϯ�ի�� �:��DT�����5{{�1����t3#ݟ�h=�]� z�>���������6���;�����m6�6&��j�5M:+F��&83²u"��%}��&iOO���دIveev�S��Z�d0�?9����	zx�Ϫ-���y�B��ޏ��W=�3n>7��X��r��g��9����'C�ߜ�ew��\v�WG.�g��:nOw�f���ókcE��Am�We�o+<�a�:V�����mIE݈��,��{y����OC,nN��;
��Mm�C�������@���!)�:ђO_�ʷ�C��ZI��ϟ�������vu��S��/��OcL���C�x-N�6�F���t�tz��g�yh.r���Cvw���S`�Q[p�
```

======================================================================
## 会话 389
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/newHead/aki/aogusita.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR  �  �   �/�  &iTXtXML:com.adobe.xmp     <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 9.0-c000 79.171c27fab, 2022/08/16-22:35:41        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop 24.0 (Windows)" xmpMM:InstanceID="xmp.iid:14C6E9C678B411F0A950C2AE1A38803F" xmpMM:DocumentID="xmp.did:14C6E9C778B411F0A950C2AE1A38803F"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:14C6E9C478B411F0A950C2AE1A38803F" stRef:documentID="xmp.did:14C6E9C578B411F0A950C2AE1A38803F"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>���   tEXtSoftware Adobe ImageReadyq�e<  �PLTEGpL�:'�(.�^?�$�bN�6#�:!�2#�!�-�?)�*��xM�zQ�~U�H1(S7"Z=&�`>�lL�����E$�g@�1�pH�'����*��c�>.�.��N%*�����`�)�Q�x4�h<�#��\�W$�9)�1�W,��U��^�2�;733�0%�P-�q3�y6��P�����U����H�h,Ќq�nN�@ �\0�(�_*�s<�zM�[5�{7�F,�`0��[�ֻr
�S1%�2�"
�K%
�Z*�8sca����i3�mB�H�R3�J6�+(�J5����yD��^����ɮ�n9�F7�(��Z�͈t\J�:(��?H8/F
�iS����g2GA?1~�"���ݦw��]C�Ģ��WC4eP?�~d�;�sQ��jRLI�g3�&$��kP$�6�\>��.ो��c����Ϯ�.'bYV�$_	�tI����{�^8k"�fE���T4�yD�s\�1�ڻ���n�R�+����M#����QvM-��t��w�}Z��ufB��gI�~ql�ٽߓx�i?� �ڒ��g�Ͳ���v�~`��ۿ�_�)'����*˂g����ϫw�h��}�?ȩ�Ÿ��������N0�	Νg�@=�u]�>5�S�W8�뮨u2�Y��   tRNS օA�D��(i�f�f�D�u��ճʖ���x�0    IDATx���k�n�˔AZf;��k��<5G�s�<�т����)R������バä4Ƀ�����$�H(�B`]�[���:�ð߁��V�����W���_������Ņ��0�dQ�"��m�O�	=N�0�=���T� E��a�a�$�iSQⰯ<v�1�����d�vO�R������/��g���eă����U\wQʘ���tI�<�	����u��8��#m��!�u�C�t?]�]�Ѽ⽄~@�)�<��<�_�Y��	B=�ɒ$���@F�랾h�
Q,9�M�{��o�ӣt�wGy��h�-�fq^��B�=ۈ���)J�,�B���+�$�3��E�����]2i6dq������"߭�N=u�A��墭SE��,�͆G7����T�����/(n���I^_�1�^WQ��r��9�����L�л��O��}�wS�1V]�Ĉ���y��(��!o!����͍�%s�CS���.��a[=I�S��m����\U�����m�r���}���<A��r�,f�V����ΕqSL�-�[��-���;E8Ř�l�'�#�W��lnl�:0�E��f�ܿ�Bɮ��|�t2��Ǔ�v�I�n^�s�0���=��+���7�>3�ٟm�r�
�9C~?m��&�]��<^(�y��:��	�L�En���M}����3��<	��/"�Ўt���B�&�O�!Ѳi2�I�
Ԇ.@�ѴG1�m3��w�Ѳ��NG&X��m������T��u�O�Pt��O���}�/6SVfP�YD�t{�<�R;7�=Gv,g����y�\�10GԻ��d�dcK��z���Nj���$�����"��=��(L>�f����4�f=�+[�'�W��1E�M2g%; w�������lf�{6��
\�����d ������f����x�_��5�Ov��8�d�1�á+�*Q\�����M�?�	�u�H�ظ�#;y��u�Ř��6t]�b�c�͞��nk�h&��C��S�UEK�u���uԋ�$��"@�� �T��m�q�\�`=��.�VpA�֜���V�E�u惧G{(j�E_U{Z���2����NF+H��t�=���cIs:o�ޮW������A���O	��Rg��G�0p yܖx�	����T���(B��
����͠c�����%Yxo��0]+�ho�1b��̞<���^�L�~k8�\��h���:i%��-{��,]�x��@��Ɂ���r.���ǜ��;��K��>	�C�m�Ն���Oo��խ�t ����6b�48X�W�+��6F���Zo!�?	�ɚMa�0��8�.�j��otF��%��_+���>�tW�{����qs�ag̹�a��@����T��+�^Y��'�R����J0$�j%�Wj���	�RU�}�Ļ�#��MWwN��eTo�c�W:d�݄о�q2yC��
```

======================================================================
## 会话 390
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/420ce134e726480f9fabb28d22bd160320261208.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��              ��    ��     : uIR$I�)T�Q%*��/�.LwS���4��Rj��\����jk�s#O����q�qyqjVb��j��S2��;w[4�7�Vt�@��a
�+�2m�=k�s
=�EMM�=�)�u�:��    : uIR��R��"i�LI�_�M��EեJ��:��sEm`�b�T�'C:��9Y���m�S�ƕ6�Z�E}�c�h �U�6��ZU��SS��D��%�g�t6S2,i�������     :��,k�*�*�rߊ�o:���ړZ��R���*i�y؉����Y�UƖ-5(�x��LI���8�(�aS��I�5uJ��A�z�#�ǩHLUKl�nꥋCܗ�΀�<�    ��%h�2,ɷ�ǔ8���&./f�8oIyT2sb�m�y�l1�~�M�7Z:ӑ�!���ky��m͊庋��Wʬ�szj�eCTy(j�VHUR�ݭC�]��=:My���     :�n'.K\U6um�#�����;u���Qrx��nF��m�YT[eSĦ�%ͫjEg�<�Q_��Ut����Q�ʋx�Qi2��á���RP�`MBb�i���[:��s��3ӧFy���    ���wuR,B�IbuNM��"��=�N335y�sfKG��n��K[�z�h��uȩ��Z���Gݥ�q%
e�v�+h������j�R�GbD�5!�U[Ă
�n�k�.��0  ��7 4"h&ְ�����d���u9O�̚��W����խU�zWg�9�����!qƀ�a��[�J�w���R�J�TW=���+J��<�򙖬��J�%MMK.���2��7q.3�Ѯ9�:9�   ΪpJwҩ�͕�)O'����[�����f�*��)�ƞYC�ϻWTw��)��N�n��%��۹YUK�X��W�jô�*��Ie�F�ULvc�s���|��#]����I�����0ڱ�cˌ�o'��~3LF��w�� 
+D�������8+(,+\��_Ȭ�'S��neʬr-�.��K�w���Ҧ���C���l��Ea�{n�3,�ѷ���iLŊ���%VXg3�j������ո�.Ȍ�ڿ��磕6L\e��y���\�O	J���X� <谚�@���+P�x́�vc�����h����n�np����zֆ�kBG�����;���H=͵fSS�����cAa,��k���N��|��C����g2τ׳+c��e����_��nD+�|K��W��m�;K:"����:��m�B@��΁l��6�W����"'���#�iث8�in��B����S�M�\�e�_@�"�O:�j���Z:����nt�rcJ�m|������ӑ$�mLkEWoC�;���h�{��K1dH�$%� ���Rx ���sQ@�؝	���(r#A#�:�'�K���s��-Z	�n9��l3�[�z�@ݕ�����1�M�D��p���;£ǟP��������k^�����t��e��KQ�����Z����#
����     :pu 9��uL�$�-;�eb�ซ9Rs�n��}7��!;A��$瞨�?Z��;�RA�o��5.4�'��i�Yն���v�l}�����/������T��|����`����VJ(�=8      �8� p�qֺx��ZA�=i�l�ޛ���[E��S�����E���^�#��I'����#Qk@��^D���袼���L[3k#�Zk��W�R��c�嬂�������a��g     Nt: '��� :�8Ŷ��b#����:)��v�����]^������ܷ��΍�աw;_�:�^Y��[��i���Z�p�ϵA�.�s`ɍ�.D�x����f�\բ+�a���ڠ�Q �<      ::t9���Gx��]w����uviΊ��!��N84��ʩ�݋�䞍}� +��|����b��=�*�;c��Ia��33y���}�6��
|��]�����v�m.L�S���Ը�b�G
� vy�       p��b8�\a��W�9�
�~�|�hh�n3�y���\�]��ڇܸR�ˊ����^�ke����M�t57Iÿ.?Ύ�l��,��E��!֍U��;�̈��Ӎ�Fˈ�uq    �t:uJM���6��^��[�O���gpزz*�ݥKp�I-3kt�z[B���&�V�œϥ��/C;+7����-N����U�#���A�����{��d��Ѥ��>�Zq��m�`T� �� 0     !1 "#023@A4$5B%D��  ��X�z>��w(�FI�fe��&-n��n�X��2���F5��Yƻ
=j uf���0�XLgh��f���4R����X"łA77�"��n1Ж0D������p� �A/��^�F��t�bsĽ��\�!���i���9�M�ɠ��Ң�5C�b��,X �k�A��"ʗS�C3��ţ�����-���G��+r+�$��.��V6@�Qf���м�j�jM�iXX r���D��|B��r����n�/{A�q=������]z>���r�x	�۩e��3�&V1ot^���A,����Q�ց�iE|��5�Y�!=�x���.�גؼ[�zW��F�Z��ٜ�-_�,e�?u �n&��*+�i��,:��{��}s>W����o(�L�����v콛nr��Vr��@!X!u ��o�A�d����LE���<��3Q��z�Ĥ�{F�>Em�#���)�1��GR�i�ᥪ��6+@~��X�z*n
gbv �
�n�6"iT�X�Q�7�i\������ H1���*��4�[v�`>��e�����cM�S�{>�@;X��,ek� �EhMMMzY)^rӥY�d�r��Ƭ�ƌ/���?�Cm[;V��U��
```

======================================================================
## 会话 391
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1580556445625065472&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 0,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "3405",
      "collectionCount": 29,
      "commentCount": 16,
      "createTimestamp": "1796875621000",
      "gameForumId": 12,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 1,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue.svg",
        "h5Sort": 4,
        "id": 12,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "攻略",
        "rangeDay": 42,
        "sort": 4
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/newHead/haru/mangxing1.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260319/1ded883a6e4c4ae5813179a3878f65b020260319.png",
      "id": "1580556445625065472",
      "ipRegion": "河北",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "地点未知",
      "likeCount": 2908,
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "不太推荐打这个",
              "type": 1
            }
          ],
          "content": "不太推荐打这个",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 2,
          "imgHeight": 1410,
          "imgWidth": 2559,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/44f0ff4137ab4e2f92569c6d91a87b1920261210.jpg"
        },
        {
          "children": [
            {
              "content": "配置为01长离+5链维里奈+00露帕，其余为试用",
              "type": 1
            }
          ],
          "content": "配置为01长离+5链维里奈+00露帕，其余为试用",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "长离机制：每枚印记能给两格核心条，新增重击后、大招后自动获得一枚印记，打三次强化重击后解锁倍率翻倍的大招",
              "type": 1
            }
          ],
          "content": "长离机制：每枚印记能给两格核心条，新增重击后、大招后自动获得一枚印记，打三次强化重击后解锁倍率翻倍的大招",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 2,
          "imgHeight": 2152,
          "imgWidth": 1272,
          "url": "https://prod-alicdn-community.kurobbs.com/forum/16480d12cf2c4d9d8e2545783c2c0dcb20261210.jpg"
        },
        {
```

======================================================================
## 会话 392
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/avatar/20260319/1ded883a6e4c4ae5813179a3878f65b020260319.png HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
�PNG

   IHDR         �x��   	pHYs     ��   sRGB ���   gAMA  ���a   tEXtSoftware Figma���c �IDATx�}�������ھ���{��f�z��w���f��@ H z	�wcظ���ޛ�f���Ik) @�,�4���w�=�<�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s�1�s̱o��_��s�ko΍�c�����y�q#v=hT�O:z�"~Oג���?��6��^__�2���~�9&�! �9�ؿb=��/���~���*�DO
}��K[[3�o�fH����>Ȧi*��E���cT[c������#2�^i�,�a���飝��&\�EUUb}H+ꢵu�P;��¶_y����6��*+�cǢmڴ��p̱o�9�1����͋�^�A��T�Ҙ~�}���z:�-�=i,�zu�����O<��%O!7�|�G�3o�?�A��ϳg�t��e��8c�5����S�@!}�f���P�m8Lgtx]���gm��i]�Ζ�[��q��oذr��w��r���M�^�`��c�}�� �s�6B*e�/�mY��]|���KGۺ�af�����MC���2P��E����G�����^��=-5���ϙ3�����m͞}��pv�eg|/�S�

�6�f���}�n����U�w'�:Z[�>-**�Oz��1c��;�O=p̱��9�1�>߾,��kCy�5[ԩ'`��DOï�| �VC���!\�!޹�(�w�Ju���kzo�7���k��{S+�{�i�<��/q�Bmx"��*C���c����|x;��s�Z˛7�u��ᣮ�U�S��\����N��b��،����#��s�af#��a���]����x��/_��g{��y��{��z"�^|�7�1Ǿ"s�c���~���ٳ]{z
�TJ9�����N���{D�b�8�$F,����]hnva�0���C�5�M�l�pw�q���LF� 8R��n����]uS��%_�{�N���G��$������j=���>#��6#�J���ad:� ��`�5Xz�5ƺ��Q���K'��F��.�<}h�k�������K�P<j�Y2r7E�d����L�UJ
CwN��K���,�����+�?���Mln�	�QT+HɁ���A�?=���h�bsg/������$zI��ӆ#�nT:]�>J|^�=(��P�,觿�=�aO2M"C����&;!�#*J*��A����ڨ(�yO?��Sk׶~p��O�Z�~F9q̱�_s�c��,��;:����~�8pA@�ߤa����~Iii�5�z<��q�?i�g���pc�F/�:ʇY��hi	����>R�}3����+�V�b�f
N{3�Z�i�]�������oM3���$7>�$�D @��4�L(�����3{ﾫ���Q��,����Z��J��Z����+P����Ƿ^��X1R~�iD7K��TN;GAu3yH�.�"_����Z/2��u=�.r�����W�W׳D"�7��v���ɉ~�*h���Jv���f���ol����>��0�D��@�ը�|fn�&0�����!��'��=n����QY�.e��TQ�)%^FU� ^��AZ<"���~�0��I�K�K询L"�mkWW������|��;�C��2� 8�4q/�ǯ?��\��������l$��2�h�஥�v?,�Hܺ������?�����638v�UUA��l�TD^z'FPQ�%Еnjg���?�?C��^��j�Цn�5Ͱ^���w����|���|-�Y*�ɀ˕[�U���ޫ���1������s�@�8m�$ /� �>
2�m���P��[��/ߎ�(5�Co�NAɞ��z��R�dm����oMah���]o���p&��b����>0�-v���8�Ϭ_���
��5"���>y���N?#y�$a�����+<�Ϛ�e��8���]=�2|�S������Pľ�`�A��ZY�a�E��I")AvP	�17��CmkjY����y��?����	8ʀc��c�9&��+�x\��%�����+ܿ?��%s�g�-I��>�_J�m���֎()���R_���S��}�.����e())%@⩧��e�u���2vS$�g��ei�f�1��G.����gI�=z���)yo���L"K��L�x�bJ�?���z5&� ��OD��B�Z=�b�����'�R��
�ٙWx��i4�T�]/���!�9��'o{��r'anm����G�X(��[d�W��=�����7���R�?�@7�L:
�p+a�߾�>=�m��	��x�G��l�,DQ���<���1��k~�5/|�n��t:�]�(���Gk��}��N��;Eo���vI&<~:/m7,v�����=XWߊ��]D��PT���"5����E�8a0K��|1l��ZRR�;㠃������[�tKK˭�'_�	p��0Gp�1k����*�>���a�EC��*j�wXV�7m���Cj>����{e?e�?���_%�p�A��!������&4zw��f���C�r�s�4��Q��*ƍ�в
```

======================================================================
## 会话 393
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "a354faaa-2ab0-4622-9ae3-67d476361136"
}
```

======================================================================
## 会话 394
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/44f0ff4137ab4e2f92569c6d91a87b1920261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� S8" ��             ��           ��    �����#��1`�L���5վ�����}9��W��
㝪�Eu��c�w*�c�U_�v�tt�IVIH@B�!$�$�a�+		A0(fְ/GX@
�!#A�e$�$`�`h�TH	�JT ���1$�@	  0@I�I%����n`e��C	$  �BI	>���oG���u�=i�I\��G���g�_�[ג�6�42u��tk�^)�M�+��J$�$�,��Y�	!$�#�Y��44<D�&4U��4Z����B	�`�e�c�H		�����b�,�� � �I�H`!� 	��%�]C ��I,��H�!!�����̶�4���ƅv�-V�ٶ7�������G"X����F�+��T++�JHP�Vv��YX�[e�n��Ɛ���iD�A"�2��C	$h�vT&K2�&U�U�@�X�*�5��� `���	", �@ I b(�D-�
�WRA$	PE�A�$!�;{|���*���KD��zOe�{<��9���;]���C�ӉoMlX��\��6$2�Ί�THJ��VQ����Q%�UC%��H�B	\	)��0�Ȥ)cb12�]Zj�K��;8�<��7Y�>����G��M{9.p�t�X�Z��A�Y�8E�(ed,�� 2�,,sQI�+) !�X*�ʲCM*��;5�P�f�fyG~�9ڲ՝g]�<����X��b��{���=.�z��%�>�^:���b�k2��}�tY5!�$$�$z�II	�mJfL��S"��L	� �`�0�h҆=�u�钏7��9�씋u>f�f�[Ǣ���r�s����(����+�W^y���:�乬0�C�i[���AC1Yu$G
�Z����a���	 d�I �j�X�X	��!ߒzyMy?O�3��:|���	ߜ�ef�ߝ�q�>���κX�2;��\���.Ϝ�5�ys%+�{*К�_Yͦ�,"HA�)
��2�oD����f�KEdh�X��d`�T�B���iΫѣ�˼}8����5�*j������7s����y=�������ǋ^���S�w�6Q��-17*YlT�!@��Q $�MU�g.TX)#�X�P�PRR �0BI��w�c-��꼯2_v<,=א�`ek
T�2��2�2�sfk4c�ec\� Ő`���3���"Ƥ��+mp ��b4X1H<X	*J�H$eh$fV��e.�gw��}�omM�~u[g��"��2ic �h,�o����f<}�����/��sζW��%e5��.RX.k�.R<*]5�TLX��z�&��N�d��$   )� !��Hu�������=w��:uC)��XQ�l�E��O_=�<J{�%�bl+��a��l8��ٺl�VcdI,�HAhI���je�IRHI	$�d� �`RT��H2�+J̯4����oI���<��M4\W�K�c�g�j�
���UՔ��������l�~��|�x�YW�ƈ�(+���5����ѳ�ਊ 0 "Q�A��#  0�Ha�v��U�`S4��=�}O���Y������?3�ߑ��;�۫�?O%�k'���W/,�}��I�͖u��5$��E�:�#=dK!�!�2I$��
!�0���a�V*ҳ�M���ǰ��&;���p�_I˟v=�����FgZ�A��%���-E�nK�/-OW/�Å/����\��]T\!����p�  hH�� B�!ƂG���aӕ�U�¦f�Ҿc�,�xܝ}OW�>q�����;�F\1_6�*�$�$$�@�I�R��$�B	2�d$:��U.�R�3��!��a�cX��=g��>^E��m\�} �^�\��+����$�Wmo3aS;XAQ��[�\�ފ��3�������w�ߕj�XEqp�ŉ"��(`A��	�P�U �X��!$��$��̕�%@�U2

�DH�I$�$��EBI	,	d��b�Ob������I$:z�$�q�u�g�Zi%�l��_D`9dX�A�h�v�6�luy]�7�1-���Fz��Wc3\G�.�tD�Z�b˟E���4��R���������|��=���bv�u�P���P�`cACA#�H�A`+�
�R8��0D0C@#p21WW���<RvW��ۜU;s��y�wGlq"�����Nh��惧0!Ԝ��{�a�<��Iˇcg���2w3���<�gNs!Ӝ�t�4����&�p�uh�Vs4�˳��p�r;vێ�֝<~��6�� �j�~My�����긨YrY6��NU�:t<�Y����\yl�y�]8Y����n�|�n�X@��a
Pb `! bl�
D�ƂF ���,�l
�
$p$x0#p��e��h B��ܮI,��%�Q�mE�ؠz�*`)$ �B@` 0��,y`���I�U���YV��ηt�g�^��Oo��X�N^ʳu8�UE����O6n�=�;������3]��̉�֗�-�k�u�gK����� B�t��~n�s�u]8 ��aC�,P@��C!2�q*�J�E�<�@�����nB"2�CC�.^����f�!�1jrS�y���X�ճL�Vs���qym��]�7f]�oK��������8��z����|���`<4$�@�l���Vͫ,U�^R<6[ �m�;����q�m��n��e&�_�6��_]�,wD�����tZ�%���y�)���0u2�����|�輾:{pJ���
�a��,UybF! �E�Ҥ�V����KuR�@δ��XE�YE�BlF�*�@��=�ϥ>bK���C��ҽNo=#���;7p���(n�裞��:�鼛G�|/2�8�4�u_�k���M45L��r�A�'45�8
```

======================================================================
## 会话 395
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/16480d12cf2c4d9d8e2545783c2c0dcb20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� #8" ��              ��             ��    �@ ���ڸj����+�q�q�q�p��ۄۃ'x���8*�����z��������� �����=�pzk�����r�p�g�8z��ė�pxi�<�;��w�4؝����Ď���۸x���R����=�4���;G����z�x��_�;[>�|�I����>�|�>�|����DLO��}.��}.���3A���H>�|�'�o��o��o�G�O�G�O���/������b�����m.�@   D�'%��c�5�*� L�@6K�jD$R���JD$BE*�1\�.
�kcl��þJ���X���ȋ�f��~f)s+]�]��Ǭ\��܉�Nn.YV!~��-�r��h�V�[[6�[11s�����gX6�[��5S�	D�A(�Q�J �I	� � 	�.�� ���'�� �  ��k��"]���o������Q�k3�Z�)���j��N�;Ϻ�ۍK5\��!	�J�J�J�(��3"��)����UMU̋Vs,�J�v��17:G-F~� �"�޿�Rd̺�&���R��\\��Y9E�j��E�%�E�e�w-�ldX�a�L=�u�MT�U$&�    =#�=�:��O�����{�%�q�hH�O�Hꄠ  v�]g!U.��`��q����2VcY͓�5�9��d�2R�J"�5���B�J�(W`��BZ�ĭr���P����Vu��+}f�9��l\]����8��ش�r�I�g��E��b�Y�q�"�j�e��"�(��h,۽n,�Ȳ������sq(�nZb @"`�@  @ H�Rw܎�D�wl	��Tā#��3���  5�}��j��(��RD̔����ST�R�!"%*��!%3"H���U^~"^�+k&̙
k9�SѸ�z���:<k��y��lZK�`ܜ�s�Z�q�ɳ&�$ϯR5���~�ꚛ�*���ɚ�ݻ�E�.�Z�vܶ�ܶZ�zэ���.6�w����rڋ�[��Q�D\��bڱmp[\��b�r[\Mb��Q5�B���&�(�{����uBP  v��g�:"얦�ՊfE6r%떣"b��P�j�++��b��BD*��:�iL]0c:�m�+��fKJ�R�JU
U��mpP�KsX�P�P���
h��ݻ�E�.P���l�n��֢ͫ:�W��0sx��28����>ϗ�5Z�v;m���F���{|��3Z�L��m��aiN��f���2md�f/RZ��Y��F?�r)���*���#��Nӌ�=��}�:�(  7
�i3ߜ&Jb�JfD*�QL̑31J�)T!""*�H��)��A�l�Wyu[<h2�4�An�T)�D&HH��H LBD$BDS]%�AE����Q-�wh,Y�jo)���Xq�n3n��l;ytx]�q��'�ꔖ��#M�z �l�F���X�6�[��b�iV�\�׮��7��y~�]yy=�5dv�휾U�u������{�u"P  n�����J�LU&JU
f���2��)������b�P�c�mG="j�mlb�.e����J�3��Lت���V5E���Ԣ��H��i���W�,S]�oQ��mmڻl�j���f�2��6�HSj�nՎ.��b�[�űqmW"�ql\[��ڒ��V�աr(�ɵJ ��z�(  3�z�]��E%��g�*��ȉ�Bd��Jd�� H��D$E���ѳ�]r�eUH��J"JS8��7
*�-�"ݼ�1�SSzܕ�@��Jmܢ-�r�ݻ�-�w-Żw-��^�qrqE��KV�_�t�$���ٚz��8�H       �&�)���2�,LI����/R%   be����3����B�b��Z�Ȅ�	�"*�BD$D��Ĭ�LBD$DȀ  V�S"��&��� �f��P�@��Jh�������Qn�qn��E���1r5��3u�r-S-���ǃ!�2'k!�2X��c�*���e1��b��0�c�Ŕ�c�8�` {�����H�  ����*�u�)�	) H%$L�L�$BD&JR#��pkQqj̫�5F�����ko��DL�H��LyEd�LE��r��h�I�`�]Usn�J�e�a�U4Ul��v�-�B�j�e�q�-mX��psp��c��S�|a��_�N��|y��2�ȫsU1	�	RBB$D�	�D�ҟCὮ8�>���������ԉ@  �8ɦq HBDL�	����vux���4�5E�Xhw�
ȫ]6e���i:�|��h� J$�nAf+���L���52NN\�n�
^�g�f����	�Ԧ������cZ��E�����Z����Mj��Xy8�M�1ֱ��X�&��j�(��	B�4�(�(�I@��K&
```

======================================================================
## 会话 396
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/b0c8b02421c94976a9be8ab06a328adc20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� W8" ��              ��             ��    �                                                    >�+��k��(F�t`IъtZ���*��K���)ED��+�P��P��R��$��-D�KQ!-�8��pk����4�_�&FjI-hpRaH�	ubwI�6ȓ�4$�c:�~�Е�5Y*5BJ��$诈�"6Ɋl���؉����X��Kj��Ľ��s��iƨvg��(v�q����hqj��Xv��ڜTv���hv���kqA��Pv����Tv�� �w��	��   -]�$[��G;��k�pP�EhEhx�z����Z*QZ
TQ�y����g������1ml1�oz.^��(���ޭ�%�<�>v�8�zjx��uf^-̤���u;ߛ7�~.��4�n-x��l۽l���ƗK���n��my��ZQ@PP���B�R��Q��ū�{�0��L0�w远;�JD�  n�[d;�+ߝc�-$���͞l�1&�Y����X^K��|�6�7����<�4�<=�/U<=�/C�.h�ݽ`Ϯ.i�r����
�|�/���gc��=cl1��2=�n�E}7�:��5S'���f�f,�\=�k��k����v�j��e�9%��z�j0�Z��>�KJV�
 � (V�Z�P���$�Y���/&P�Y��r����ˆw8�	@  펾�u}��Ζ�T�gd�������ZԵ�f/���S�}�<W�OU<.u�<=��_U<���Yz��.�n�+Og��l3�{����z��#^���x¬��m�-$d�W�1��
�#�[&���n%x���c"� ����m[��n��l�Ȳcc��F�{��ķ�ľiꇇ�R�G�E�@ �E V���P���@UiP�Z
ң�p���(  _���'_N����5�)�ߓ�kS���1o^�J�R������y��V�<��2}kvA�x{m_��r����,?�F�L�E���k��=d�1nԒ�3��-�٠���1��kK�˒ٔ�r�6e�ϻ�KVo���5�]�-�wm�mݶcc��ˢ��5��(��2��ZJ�D�D��K(D�-$�D��4�D��J�E�����](�E�)�#�P��w��+)ܸwr�R%   `�`���~~k�y�G�TEjy�}�z�⾇���p[\�mpx{^�S������2�4��,�kSϛ������_/C�j(�S����<��/H��<�)P��~O�Z,y�d�v�Z[v�ۋ6�Z+-��k�nI��!R��+d�]�=$[�{(��-���Dm����q����y��ɇ�UI��5�o�ߓ�}T��,@:I5>ናt�$�9�2g�ܸor�H�  ���diZ��G�O>�yz<���Oj��jR����TQZ���yz�EF�_��kr��3|X͌k�vK��(
zG�� TQTR� TQP >��m]�Z�r�o��-]�-�<l޴z�D�՟�وf�o�]FVz\M�#m��\�y77�H���ͽU	�-o�N6xؾM��?�C���[��x�7�H~�&�Xw�"���ne�ȇ�7�+�xwq�H�  ���dv�w�Ejx��Ejx��X��{�v�.�*���QZ�kQG�yz�枇�9�����L�ڛ��Y^�|�3}YΗ�j(�(�<֢��[�f�J��1�K�r�)
�TQQ�Ϻ�\�c���n爷j���n�ͫ�K�8����z9l[�H��S��cV�ǦHƮ@ŮHƦP�eVR�k�1k�1�#�1�41�#�1���û���(  /��k^���Q|�(�O5�O>�(�5�<ֵ<֢��*�*(�O:mަ��6�1����z�ᥝ��d��*(�O/H����[��R�������n��nz�V���Z�ϯ'��G�w<�ܶ��ܷ�{�Z�z�X���\-�]w�r�15�&v��n<�.��Ҡ   @ *S�EiA�3�iR�Ǉwe"P  &^-��uǚ{�G���y{��y�E*�yzi�x��UTQZǚ{{�*�v?�2^�1�<W�  *QAg�U[�}ǏT�]R�7|�k�����|z�y���[�r�n��kn߿n߻e����yz�u�|�[�V�]Z�~�E���*^X�^X�z��z�E�yd^Y�]ZV�ջ�߯ �N������(  '4���)J�*(c��p��J�)UB��U-ִ(�)OC�6N������cٽ���d��/�[2(�J* �iBªȭ=G�7���Y�z��=�V�o����[ԥ�"�=[)oגݿv�ߏV���-���5��v3mae���C���%2���.�xx��o�k���<Sڼ=P��"�ּ�5T��)OC�kSʵJ{�����f�n9�9eR�;����(  '4î(��
```

======================================================================
## 会话 397
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/35b27d75c81849b4af8e59ea90ca895b20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� Q8" ��              ��             ��    � �e56�@۴�M�K��5n��ܴ�r��KCv�z7-0ܴ�7M(�4�7m-�H7m ݴT7� ݴ�v��$-�v�Z7��t��I��5n�c�� h}���mځ�jݧ��nZZ������H�����gh�|�П�~�P�~:����:���磡9��Nz:���磡9��N|:���à���(��    d�G�N�եu x�B��
Ҿ
J�J�W��*Ҕ��B��B��򨷍��f���_U<bg�1��sJ�e�)�>��匓il��{-����ʴYȳ�]z��,��Cǟ~K~nx�~.y-[��[6�Z1��1cI �gX�/Z�׋�#�=y(
R�(
+B��J���*)P�T�*�EB��:�I�����   `g����j�b79̩w�mD�a�'�%��z$t�o�=ZX�C�P R��QQJ{+�y{�<����c[�20�����_c6�Af��=��)��M�,�q���Yʿ�1=�:�Y�k$+�����.����-���-���,��mlۻl�g#\mV�̺9�y�<{�<���Z�h)Z
TP
TQZ  ���f!�p�*����4"9�lPR���»�J��  ~�_dPw�]��s���*Z�f
�����R����E���g�^�W����xz���x\�꧇�����vvU4���1/Wɑw��p��QؐV'{6OH���y���I�(IW�ݵ��7�%��\�	}���J_�[12�y1�`䞼\��\�-�Wm��޶Y��f\l|�h��wZ|�o-K�ϡ�ǅG�z����@ *R�ǚ֧���)_@¹ͩ)UV����z�*ǚ�TV�;��Q*�  5�"o5��Ң���ד�U(
V���{-��<�
+S����<�/C�}5������d����jia�8o=l6��~5��9ec�bG�m������d�73?ep����kv��־�'�L�d�o&�����<E�wm��\�-�7���X��iwzL�-��/�z�Jz�枇������x��ir����TR�*R�� ��E*#����,�J   ��5�D���~tz��ꧏ7(x���zU�⾇�֧��V�����x��⾪x{^����i�6E��G��?",S"IL؅e�Hu�h�V`X���H����z�zb"2L��i�c��=�t��x-ۻn[v�[-۹�j혵��\C�����m�QT���]=
nd'�4����R�V�b��^ON�l�N�9[�xNQ�[^Z�NZ�D��^�Y��`��������Ù�,w.ܥ��@  �6E���~eE�xz����Z�_={{<ֵ<��<=�/C�kSʵ<�)OB�����7���._u�O�R�}�/C������<����<֢��*)R(�<�+ͻ�bߛ�v�Y-��-ڽim۹�j���؜����b1!�nsd8u��9��C	�� �Ƚ�������KZcl�3�'��� ٲ+F�3/ ���}jM������b�T���Z;�IM������h�pɜ3Gr���%"P  n����~~^��z�G��Z�,eV1���kS�kE�*(�O5�O*�S�/U,Y��1��C�q���8�\���+R��*)Z���+h�ǥd�]
��@ �Jx���b�T�n<[�i|[�l�j咻��*��Ct������Y�$/Y�%GZ�ȇ]�#�ל��^r�܂�`q���u�r
�w�#���V�j}�̉�q9i��o�Һ�o"�H�<;��)�  0�1,�+^��֨��<�
+SϪ�_5�*<��+S��)P�B����j����5U6��ĽyT[��U�V�V�iT^�cW*�7���<\=���(���^O�x-x�l����Ż��n�͛�c'p�{��i����f��>�]���
�>{�mpZ��n�E��itZ]�E��itZ]U��E�Mk9x�*S����,�J   ��ĳB�{b��C���_C�j�kR��(�O5���R������46�}���̻�>̗��|�l��T �>������� �96��T�*)�߃Ϗ~#ſv�ߋ���ۏ��-Y�d����.�_�����i.��xn��#r6/��ud1ѐƩ��q�ǥd��K�C�Eq��LQ�La�Zq���YH�  ����:�vǗ�E�K7��}��f1���T*(�B��O/T(�B�6U�7{{v��:����c��OB��Lu�+m^�]���Ke�/e���^��Я�<��Sǯ��m{��-��[���j��rΪ�6޿3
)�)ct�#QM���W�e�͓�TUj�)U(���R�B
�V�n� ��q�}���ң�p��,�J   ���M-N��� UO5�UR�T=QUx�ןh�طJ� T�*T�6W���T C�=��\�]���<�Z��SסZ5�����	�Tb�/MԞ覥
```

======================================================================
## 会话 398
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/36600c44fefb4409b786ca5fd6efcd8420261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �8" ��              ��             ��    �@                                                    ��jv�=�Y�Yݸaܸaܸa�8H;�}�\�
;����A�8߸߸=���|=��zχ���������J�:�;�;��;y�lü�:�;��zK���p�N��gp��p���\,ہ�=���j��ad�W�ُ`�ү�o�菢�8�} ����6��5�},����4��3��3����h>�|�>�|�>�|�>�|�>�|��o�G�O�G�O�G�O�G�W>bߞ��oe   MX	�X��搙
��Mt�)�` �D�����	�"D$R�R�`�.���̻2`d[�c�c�2TR�DY��#/��0ت���V9��ko��c ��ɦQn���(�If���j��:�biwڌ�+wm�Z��H��a"`D�� ���5�X�B��Qx� 6_C���҉@  ����R%ߝ�&� �͢��>:fǆ���4�E\�)�g�� ][*�Υ��$BE*�*�*��j̈������0�q+31�`����l�Y��v/��J�j�nŮ�P_�T&mT��1j�s�B�L<;�śsLd�v���Z��ڷz�b����fZ4ع�8���D�H�L� D� ��G�`���:l$�pӱ���v|RX&�${����uBP  �a�����s���Ih��6b�΃s�&���VoW%)��RQ��P�-�b�b��Q5�B�,clm��V.�n�N�]�/:�8���F�"]�sx�׵��v�.z:��vk���:=ϛ�5��gѬ���j3-f貊�D���Af��qf�E�Ʊ~�ajwz|�Kwm�LM$D� @�  %2�Go��(�*�h21�`J${����uBP  �a�g'3=��d�j����J�L�)�k!2R�
�*��!$$B�5;}党T-Zʤ�v�F���^+��t�n�:ẞkh�==�չ��&��6����5{�b��������%���m�TX^�,�\��D��ݶY�zٍc#\m6�Kt^��n����+�ڱDV(��P�P�+��U*�J��&�L̔�%*�H����H�  ���g.��Ι�J&�DT)�́|�L�J�L�)V(V(W%
�P�[�қ\|���dej���3(�X���$&JU
UIJ�L�)T"*̈�r��nP[ǹl�q�E�e�w(,ڻjw)�U݇%�� 7���ؚ��u�1�l|��7�<�  �K���6-7.zN]��6�)��-p����Ί�(�䢪�,��$��P���|� ��-��>3G�xo�GR%   af�Y�&{󄈊�)���B�.�<��5*&f)W*�$BDEB�j5��'3$����gأ2\{��eJHL��̢H��H LBD$BDET��_�X���V��r�mQr�ū֢z�S���vxq����77��nf/9��mG9���<�ߩ�Qs=�g��.�j'l][���u��K�Z
qr�zy�S�]��n��u���i��'����8λ��}��}�:�(  3�rjw�J�LU&JU
f���2��)����+�j�����m�Ü�s��+�VWT�-��-�"��Bf)T)T"��UE�x�֪+R��!")��J-ݤ�E�e�n��ܶ��]�Y�~�Y�sl�s�qv�1-ص*Q1U����EJEJEJEs@�h��"��W�D�M��I(#ܼ;�e�D�  <�K9��nt̊&K	))�d�fJfQ
�&JS$& Dag{��f�j���;eh�7qLˉ!"�H�I�94�ʢ����Ū2 ǭMM�rV��)��"�(-۹Bڷv�[��e��E�\�9pt[]R�����.3�����NUG�       D�%4�p�p�BO��o�Kԉ@  �x�hU:�t��SE�1�M�%��	I�"*�j!0�eƻ ��ɬ�i��."�L   -[�L�wJj�"����*���T �(���+�(��e붴[��[�]�Ջ�|L�L���	o�b2��f0�la� �`A�k��k�Μ�#=�3�#9�5�1�&[e�V<J"Cܼ7ܥ�D�  l�d�&z┈H����	�	���H�PF�}��Dmlكv�FU�}�7;MT�{�ݑ	DL�H�
&�1��1TSb�\�r��T�n�(+�wJU[.D"�*���v�-�AE��Z-Wl��{��Ջ�k/ce��#O��Y����F��~x���	J�m]$&	@�&* �i�f��z/	��p�{�>-I���/�z�(  '4î!"!"&A ����[��ų}F6iBj�"� @$[��
3� J�J$�n]v�f �)��Zrk����f�>+0��W�L�F�4�pŌ�c�
```

======================================================================
## 会话 399
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/4247e289c8774c54a4bfd89933780ded20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �8" ��              ��            ��    �@                                                    (b��j��v
�5�,\�ש�v�陆�50+=0����7Z�3���3��43�T�LT30��¬�2�P�T�WcX����.�\e�t6͛lF�سՙ5s6�����e��ʮ�^f��X�e����2ۊ�3Y��5�1��8��<�}�&u��N�w-ж:�P蹣�Nu�9�:Nh�S�:N`鹃�Nh�9��掓�:Nh�9�����S�:U���Hac�ޏϟ@��@  [��"��5\��Ӈ�zF�o�R�r�j�M��n3\ R�(�����(�KW�е�d���|��Ŷ����=�js�g��~�=p2۾q��P�n�`�Wt�gCT���:�J_C���fk#�m�8��\��5�w0K����G�n.�m�i
-*���( �h 'd��O=T��e�F�dp� ����8�	@  ��>Ƞ�α�6^���Z�ZU�2ז8��/o�uZ��n-]Sn���V�j�b�f�Lr/��63��23a6��L����7)�-�k7Ţ�;)Z���t��x�:},��,�.3E�zd��f[<�Fyl0`��.��|Q���rsu���l��b�V� � �   =��zvz�8�-9
�Lb18��mV�@����o�D�J   ��9�E
��TQQE��\(�
W�Eo)[���X�Y[�����ŕ���ŵ�KW-�4��P��A�&��M���w{:�v�r����ȍ\=�eu4:����s�K$�v.�z�I��3��N��KsR�ٺ��\f;2Y.<yl0ٓ����kk��F�����Ǔ��hR��AJ�R�V�TQZ�*UE*EAQEE*r��r�P�  ���dQ{�;kZ���e�--_R���[Wn�V�j�V�j�j�mn��en�b�en�\-�"0]�Z�OE�l*U���sٖ��/�sq��Q֙�F̹P��*ǜK{�t���0W5V�1ٓ�̘�x��,��8��0kt%��״c�l���|M��ĩ�X#��״xSݰ!O{��t���O}���T���O}��G�Xxc����jxkܮ<.��<��YO���M��>�R�D�  �+#��ҠV���+R��۫yjꖯE��V/E��X�Z���j�ñ�U��f:��ًkp�x�qm\-\-^-^-\�W
+R��*(��ܖ�;rc,œ��m,Ǘ����aśt�%,�"3|p���.u��<�ԏ�tN<�Ov"�[���u2Ŝ�@��f�ȴp�m�s�k����S9Ҷ�f������Q	�U<ɷmJg���yl2gҞ�����(  KwN���~t\)m�-\(�������kR�
ҥ�R��-TR�ж�\[u��Ʒ^�6湛c���`��)P*)R 1Ҳ�qEQE@  ��-�}�d�Ń-������1c��S��s"��g��alzי�r�R=_���=f�KCܞ�rx`�7�R���c�=Ҟ=������ML�����U�p�x����V.=�ᗝ�nK)�>�1)�  4�4�V���-����ѭ��M����B��U�R�֢��QQEE4��p��qسOr5ە�\�EE��Ei׾ʵ}�;�m��d�;��Y���*-��K-��,�Kl�[�%��Lf,9��5�ue����R�7N8���w�ȊI�����M�j6ƣmZ��m���m������������M�D)�>��D�  M�K8��(����WkZ��n�W
.ֵ-]B��J]B��\(j�NZ�ۡ���63n�s
�⊢��*-�ˊ��8UV���`�ƽ_ZT�Z
TR��,��#�,\x�c1�Ɏ1��l�[>�������R&�5&=_8��[�����������������������`�\#b�]M�dV��>�2�D�  ]�T�^ض��W"�ʢ�����(���ej�*�R�EUEQNGcGn�Z�L�Kי�j��/.ȬQQEE��*�ԬX��� ,/�q��o��Խ���n��۬�q��cǓ�Ǔf;�f�y��t���m��ˡN�<֦~�ȧg!­�P�+ �QB�U*)R
�T��t�+J�p�� p�R%   kl�'�\P�(��\y���kP��kS�J.��mA@V�U(T���  �Z�a���u�E1��YJ�.�V����ˡ��cÝ.�)LwX[��K�LF;.�,�~#�}%��_�7�֜����c��z��B[��nߕ�z{�V�b����[Z�*(�R�Ej[Z������D���p�T��x�f�D�  m�d�*�R�EE��f�L9j
�W[N���i]-nE�Iv��v.�r��Xb
�QEAR�
+AP�AJЪ���k-l���ު
```

======================================================================
## 会话 400
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1580556445625065472&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "叮咚咚爆炸好像不一定要半血吧。",
                "type": 1
              }
            ],
            "content": "叮咚咚爆炸好像不一定要半血吧。",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1580722762725826560",
        "commentTime": "12-10",
        "floor": 1,
        "ipRegion": "湖南",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 4,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260923/cac40a69241f4663ae2276047c062ecb20260923.png",
        "userId": "29**11",
        "userLevel": 0,
        "userName": "J**Y"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "最答辩的活动，不配给老肉鸽提鞋",
                "type": 1
              }
            ],
            "content": "最答辩的活动，不配给老肉鸽提鞋",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1580928736922759168",
        "commentTime": "12-11",
        "floor": 2,
        "ipRegion": "湖北",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 8,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20250828/69f2d975041e4c0fa31c5b2bc46735e920250828.png",
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/katixiya.png",
        "userId": "15**48",
        "userLevel": 0,
        "userName": "O**D"
      },
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "一坨屎的活动，拿完星声我就跑了",
                "target": "",
                "type": 1
              }
            ],
            "content": "一坨屎的活动，拿完星声我就跑了",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1580974448389713920",
        "commentTime": "12-11",
        "floor": 3,
        "ipRegion": "广东",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 8,
        "replyCount": 0,
        "replyVos": [],
        "reviewStatus": 1,
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/anke.png",
        "userId": "32**56",
        "userLevel": 0,
        "userName":
```

======================================================================
## 会话 401
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/ec1ad62681c94bc78e9970317fc8679d20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� K8" ��              ��            ��    �@                                                    ���o=���e��v\a٧ۯv�A�p�mġ�qQ�p��q(w:��má�p�v�1ܯ
�u��Gl;�cu%��v��\vps�:[Q}ç��:��5�;�C�����nD:~��Ӱ���ӓC�NE�b�[#�o
ӽl"�;�Y&8ƹ*��8���@��{l��^{CОx=	�c��v=�t=�C�i�C�^uCѩ�C�^r=�#ўr=�#ўr=�r=�=�C��>.>�����   5�9��j�ci��7m�V�
V�����U�J�T[ZԱ}Ll�,��0�uK�߰c���.��-�n4+]��M�=�í��ܯ7d�Ǖ���M���9�����[2���i�̶F,y�\��55��F�����ۗ�;/�-�m
T�+B����(+J*�
Ѕh�ێ#�!U�Ud����4@*>�����T%   s��"��:�d�<�a�dй�~��it2��q��^�nd������b�/�j�j�enV�en1��ǰa���d4rl`�-��,^4w�y��_/?_k��B�^�y�9�V���s73�Nn-�K�R�b��a�̖K�\f,yq�u��˥�k^8ڝN^nn���B����
 �EEE
�V�����+HB��8wr&>a��Z
�R�����(  ���YR��訲�����jZ�Z�R̕0�Y[ŋŕ�Y[�X�B��R����54����v�X��m�]���H�R'�]=�_O7��ǔ�Z�v囸M�T�4�8�\�Û�+^w,L�7CRv��Β쵭���Ŏ�u�ܖF+2�1c�d�p��j�m��.?s���e�KB�)[J���(� (�    ��
�R��T����(  ��������TV�-�%��ū�Y[��+R��QZ��֢��.ֵ-�E)x���z}��~3.LYʮ�?�s1���9\X���kt0����Ȯ4���7��8�B'����V�mX׮lKiq�\r�ǖ�,؍m}ά�^/����]/�S�G�����Jh���KgOMd���T��d���OM��oI��7����z@��G�W�jy�c�<������)e"P  ����J�w~vd\QQh
�U�������j�en�b�c �x�p�p��wZ;�˅"�2�[�ZR��h������ū���V�mj(�KU R̔0cτ�f�(�ujcǒ�qcˌË6"�lJ[X�2��i�!�,�5���!sO<��ȷH����zS���<0�,�cYn�+	���t̱\D��^C�m�˫��[������w:�"��L�<�3�h�/�(��@  ;�VE뒽��Z�R�KkQJ��6���[�U���WQiZ�J*)K�R����9�t4kg{�tw��ح*
�UTU 
U@*QTQP n��LF;ncɌǏ.9qY��Le�H��-�1u9��G#�U����;]�PػV��gϑ<��l�����]���hE	��;I� 3�zx��ӽڃ���q���+_�mL;�i��gS���|;�bR%   i�i�Uߝ+T[J�+R��-�j*��TV������K2kk:������������.����EE*�QQEB��~*�Z�Ɍe�L���U�@
T[nKLv�i�̘�x��1eƸ���aÛ`���].'k�.6rƃ|hSw9˧B�:��I�4[�E�4[�E��*�*�:n�6��m�F�M6��l�q��q�R%   jm�Y�V��j����en��-�k��TQQEQEEx��*����Y�k�q�ե�L�x��ˋ4Qu
.TQTS�h�rۮEǚ��ٰ�rP^� )m֖[}�f;�,�~%��F;/�aÛ`���^w��.�c�|L�F�^Ϟ�%��Y�=@      h.����b��z�U@��e"P  �ޭ�%θ�}WT�kLw�6뭲*jZ�Z������T\-\1r�<����5:�b��oSGh�RJ*(����U٩tYs�Kn
�YZd�����;�.�,ŗf<��<��;�e�a�������Ж�[R��EVԪ�^���r���W����z�zʗV�\���וoC����<?�%��@  �:�ĭ]qJT �E*�J�
���PV�:�B��R�mAmG'VC�U��n�5+ÜT ��[��n,֘��]enPckh���{k�j���"�V�q�f;��c��[>����Û�OkRZK"}ȚB{|s�/�:�8gX������[j�ku
R�j�[Z�*�QZ�֤�\u6�o�}^:�%>�U.������)�  5�u��:�J�.T
��T�J���㮦�yR��{Ъ�_i�nA�w� �=RC���tw�ם<��U
```

======================================================================
## 会话 402
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/ccda737ae5b9488688a151459cb8ec4920261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� 8" ��              ��            ��    �@                                                    �s�6	�Ϝ��Z6T��g��3cg0Fkg0`�a�5���9�	���5�����`����=�&t�I�8�ӈ���L�/O�d[�ݰk2�r�]��3s59Ff5�sYh�ί$ˌjW*1h�� Χ�:�q���l�:�2��(�˻�Co7O?A��9I�9�:W5L�O<��;����htq��t���ҹ��9��9�ӹ�:g3'K<����\ԝ7E���l��x��  L�}�}7������F½.A���\P����U[�V"`L�	�& !"%T��
��Y~j������&�!I6�0s�X�{�6&=)\||��r�w7,k��h��EE�Ūm](��1j��Ś.жm޶c���K��������ͳE�"�j���0@ 
����T& ^rp��D���Nb��Ra
��'�����  5�}��K�8�z\k�y^�:��^�������K�W���z�]�z��nL��!P�X�+++��b�b�b���W�WE�'#$��Jfd����w��cݼ��e�
��a�Y&a��F&m��̌����&-Fe6��Bڷv��n��Ō�2���Y�>�Q��MtKL ��0@    L�O�x��=nΟ�NndӴ����.d�2����?�8ꄠ  v�]g)6�w�M�.�
��B�B!55��nkMB�rP�P�P�(���+ȱz�v�r.VM��<?E�s�f^�q���u=I��y~^N��͛��.F��՘yZ���˸����γ���}3k*��b�Wg&)��۷v�j��%�f��#14��&n%��K0AH @"`    HHLĒM���/�(ꄠ  v�_g!UN���T
i�IJ�(��*�\IL̔���!"ID�%P�g$k68���ɇ]�B��08_J����,k���I��vc����j{i9�:����㋻���w��R�ԣ*�c2���qn��-�wmŪ.[-Z�h����e�4~��Woղ%���1�t�<G�ǴTx���1�<J=�x�ۇ���x�ۇ���{M�O���c���'�O�r�	>�Y���<fz~���)z�(  ?
�NnG~t֑3$���r�EX�Q*����3P�Z(W%��R�	T[��j���l��2"��s*�n�X��a"
UIJ�	��P�dBd�d@��v���t\��E�ջ��ջ��6�Y*����;^N4;�g�η8s�6>i�q�e��ƧW8g��5�b�/�=u���o���3.i��5�͵5X/0�̫�g��y4�E5���G�q}��{��{�u"P  n�ҩ���S$Et��BE*��nLD�H
H�R"*�%$&V�W����Y5yT�2�03�.�D���� )���H  ��U[�������rۢ�e�W-E}_�oY��k#�����&/����z&��G{·�ύ���:=��{���p{><=��"����k����ӡ������;Z�������O��Or��r��J   ��ó�L��ER�b�J�L�)�Q2�!	����̈��BD$B�MQ�N|U��H�PD���"�v�REaUV�U�un�!0E5�Qn��.�(��
m]�-�.[,ٽf,b��.�G��K�Ff�4Q��H�圤tu��d5Ӱ��`3�<`3�<`3Հ�,��L�0��	���=�ý�^�J   ��ĳA2툊�
�*���L�*�B��)U*�H��힒��y��E:L�fþ]$�B�B��	D$Sb�L�"e�)����*��J�$E5�[��j��-�+�[�r�[�r�j��1c#p4��2��j*���t���yp�q��]0%P%P%P�@�"P&i*�/Ő��ű0����/R%   b�b٢����+���SEч��~�ā2S2)V(�̈��LȌL�x��v��d�˛�y3�HBD$B�MWz&(��_QX)*�%��E\[����(��"�w-���۷r�Qn�uj��g]���?Zbnņf9ir�˨�M4D�0%H� �	 ����'�9GK�	�����/R%   cd�&�.�� �	�������t��R�
d-段����5m��v��f�9(����h-EqW暢-݂��J�����V��_�.�uYr �D�E�-�wl�[��M����k�k�¹k6�^��܎�=���/�<6A�m��bh��1B��PDT)L�3"�B"�	��dE�c;�<C����z�V�K^����R%   cd�&�.���!"	!$�6��i���6��N��;�͹2�M%���\K;�u����ŹpgU���$�@�.^\U4$SU5v�w"
```

======================================================================
## 会话 403
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/d8b784811d434047a9fcb7c42a5da7aa20261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �8" ��              ��             ��    �@                                                    K�������M�GQ��C&��ƞ�J7M(ܴ�t���i����A�i`ݴ�n�K����n�H7��Z��=�e�v�ks�����um��3nhF�t7�.��#O&�M�u<���N��l�A��M&�4�F�%�������.�y�'K���e�i������;�~��=<�A�?��^z=��z�G�<�zy��'��By��'��Cy��)���o=����O=��xܟNύ{,�   1�u��ۺ�s����S�fISZH� Z/@%Q ��S �	��B�,���2��擇�d�U��E�.\�e�\)��^..5W�y��7��\ܦ��}���gin�թ6t[�]��E�qn��ͫ��l\��i��̵��,MY��H�b0 D���&	� �нc�NvIbk�V���`����s��J   ��5�r��9�zm&n=�;����;���4�˻f���o>�ۘ�j��B�RP�
U��&�J�D�(\�ݜ���3�X�1�q򈱑:�ر~&�3&�k[���\mi�hˠ���n��S�uJ�f=���M�E��7(�V��Y���͌��c�Z�6&�W��MtK0A �a�! $D�>��jzM�8d��i��ۨ�<�<`ID��xo�GT%   k��9B{�B����j�*�*�&D�)V(V(��T�.AD�%
���\U%X��D�o[&�K|�ۓ筆^�g�j��Jh�9R�*2�%�^߆2�t�q��ݮ=Zޘ�u�F�Y�,fF�s&��eE�j��h��(-[�D�lߴcc�cF&�y��Ţ�%�A1��@�"P&i)�E"QP�	�H�/�8�D�  ~��Rjw�L̐�)��*�D�)���dBd�P�dBD*��J�3������l�r�Eэr����7]��v���\�K��mh5�7� #�ɮ��_7w&�v9��s�)jE��&=pZ����DIn��rڷv�f��F6>n�^CI��q��"�|�=:O/z�<��#�c�ǖ=Ly\���ǩ�,z��Y�<��Py|zu'�=0y��ǚ�.O3�L�l�t�`췇��������/R%   `�aY���~ẗH��(��1��&B�J�J�(W%��B�J�J�N�md��زd�o<Žz��s$�31J�XH��T)V)T)V�&�LȄ�J@Mp[��qF5�K5�$[�D��ݶY�z�W]���o��x8���l�����S{���u���)��c��ԣ;]s�Q�H]��n��ܮi����K\��j�W6$�U���#�䓇���'��c���ό��^�qԉ@  Y�VsS3ߝ3""�JfDHB��d�H��&��$DUJF6��^�\.S�1���R�P�*�$%�H��MT1	� 
j���t�WIn��"��%�n�՛����?bt�`�ea�����������m�ӏC���Z<�z��Q�����}"�4���|�G��VZ�Z�L��n�\��O�ya���m��dF��h�/�(�D�  <�;9��%ĈT)U%32%*���D$DԊU���bohw�����ͦFf�\l���H��HD��]��2M�b�V$�U]Q\ ��t�W뤳n��nڊ-]���ݶY�~�c��b.�G��K�Ne��FޓU[�6�h�I���ն�V�\�Ʊ���kga&�v#\�+�&�s�8`�fH'ܼ7ܥ�D�  L�K4	�إT���'L���)���j��	D$BD*�5X��Ȼ����\m�-d�B�"dBD%ٹf��(�1	E�1�����+ �MT�S]n��-�+�[�r�[�r�f��c'u�L�sv���X��6��.���F���      0+�b�6�af��ܼ7ܥ�D�  L�[4J�q\���B�.�.�$E*�*�P�P�R���Й����f�mu9W��fĩMP �!",�*��5E,E`�m�(�n�L���*�����mܶ[��kn�tE�u�-cްX���%�`�5��"U� QjkrU6�űq@�m�Z�q@�h��h�)�H�j�Q$������H�  ����T��"@����HL��-�PBDEp[��F�~�j���������#if�(�� �(,�J�11�Aj����jB-��-��������L(��T-�w-[��Qn�kg�j0.Y͵���������}�����F�m�m�C7)L�U��32S5ID�)U5D�)��7�&g�xǩF�Ļ��RG���Kԉ@  �8ɦp��"�	���H�9��u��窳����K2�MT�!"&$�D�LH@�	D��0��U�� ���
```

======================================================================
## 会话 404
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/4f9223b13c5240d9a92cb41330abb54620261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� 8" ��              ��             ��    �@                                                    �w%����N�����;wl�d�c���\��Gj��MGh�j��@��@��DÇWqDˇ��pù���uW�e�~w�v�>c�r#�qXǠS��W{G%�=x{�ظ�v. �\x�z;gU'n�h;ן���k��e'�Z�<{lxE�}�<
����}��}����=��+��+��+��+�>�|�>�|���G�ϞG�ϞG�ϞG�ϞG���ϞG��O�sO�\�Y(   
+�N^�oG;1~S0$MB��d���TP�0BE2�	IE�e����v�oX�0j��*����7��8W��uX�IŢb�V.f����W�k�٪��Sf�n��E�n�Z�v�l۽lǳ��5|u6��ͳE��k�"$DUEP@!0	��J ��:Mp�1ђc� 2�������  5�}����y�A����ώ�E��k��_�/AV�Ѹ�p�Bn�[�j�ArB!"�B�B�RR�
fD*�ɓU^f)�V6i��c ��4���M�����=N~R��ƹeMUȷ����4�V�v�IoU��WN~��ĥ�E��m�j��e�W�F>6E��bmuY��WFm1T���0@!0B`D�0D�q��W��1�X}�;`vM��9rT��o�GT%   k��9Aߛ-��fX��-[�,M�cܹ1J�ES%*�*��X�X�k+MRQ6�ɨR�Sg"M}�֊�Sp�K���Ɨs�]���bɓ<�����m&֬��1��e[~.����w�u���6�����u��E�6�Qlߴ��rlF.�y��]j��؉�@A&LH�D�&  �Q�P���(�&${����u"P  �a�g'3=��d�B"�T)M$�B�Ք̈H�B��	HH�V�<l�#3+Q|�MJfDQtc\�ҹlkA�r�/��6Z,��~����������J���W��r�U^_Cf���3M7(1U��z�f���t\�[T\�Z�z�c.�pu۽Ti-l�˃Np׶��؍s`5�_�l�6#\؍{a��&����k^�A�ϓ^�A�������H�  ���g/5;�T�̊"�	c bdM�ȕUJ�L�%
�
����Q5Aݖ���I�Dg�1l�U��\U1J�	���(�I	���	���BB$BU�i]%�w1�5J(��j��e�W�Ş����[�����sz�F�ľ���X��o�o�������?L�MǞ��d�\�<����n��-^��U$EB&�(�opS��y�w�/�3�=��G��w�H�  ���g4���%*��fJfD$Ej���R�U$BDEB	002qkaN� �v6����-�ʊ��D&JUJ"RBD$D��!(�����
-]�Ǧ�ݻ�ź��(,ڽf,�<�EY�壘�L�\� o�pv٦���q�쯜_}�ʌ^k�8ލE[R�:�����m
솪�-S���5x��Ƽ����R�o�jv1o�����{����u"P  n�����LȦ*�%*��fa3$&V��D&Jf�J�S�1��{O�5�;�4W�0���]��ٱt�P��%*�EP!f��E똵��VI	���.�X����7h�t\���ܶZ�z�g�,�4�]$b�4�%Sp[��[\�E��-.�K���-M�jnK���pZ\���.P���w��ԉ@  y��s���T���a�]��T��T!P�P��!"&���V­�*�����Ĭ��	�	b"q�aYMwE��龬[��*��D��i)��bݻ��ܶ��n-Q]�ݛ�b�=�e��n4��ʱ1�s[�FET��x9�k/       ���P�'�&}����^�J   ��ųB�����B
i�,���fDJJfDEB!*����Y�{���gE�]���e]���i�)�  %�_�z �] Wi�U�YQ�E5PEQ۹mh�]��uۋv�[-Y�d����.�W����1-�8��/�A��VCi2�d��Lc���VSd��Kd�ɐ��[��=����^�J   ���M"]p���) �%$L�T(T)T)T)�o����\á�i�ϩ1r,+c��	�BDHE�-�U5�U�Y�In훵4DX[�-��Z�\���5E4UAM��-ۮ��D�Qn�e�l�l�~lk�0�r�to�� K�����皎ۋ)W%��lD���0  �|� �5��9�Jbi���"P  6N2i�\@Bd�d	�Y-���b����Bj����@!0%P%\��7-���&�nSJ�����gh�ucy{�3c/y���u�u4���k1�a���ڪ(�
```

======================================================================
## 会话 405
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/6099a1f504ca4bd7b32e37088e8a833920261210.jpg?x-oss-process=image/resize,w_1080,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ��ICC_PROFILE       0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   drXYZ  T   gXYZ  h   bXYZ  |   wtpt  �   rTRC  �   (gTRC  �   (bTRC  �   (cprt  �   <mluc          enUS   F    D i s p l a y   P 3   G a m u t   w i t h   s R G B   T r a n s f e r  XYZ       ��  =�����XYZ       J�  �7  
�XYZ       (;    ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �8" ��              ��           ��    �                                                    q�1~�sfé�LA��lO&]0�ce�d�ٱ�c2�j̦%�5�3e�aU3)�3XT3XU2��2OWp�[�{�n�k�uĪeb�ȹ��edk��t�f��C/�����6�OK���d�����e���fy��ְ����f\�Et���i|f�o������h�o�
h��� G��
h�|H� Gā
�ā���H��}%���ܵ   ;[d6����v��Ѷ���]�ś2Vi�Z�qf�T
V���EhQQ�QEhQQEjyz����V�)�`�x�{��[1��,��䞽=q�6��s߭����5���Uj����m�ǻ^�O^oXߝ~qO�E�7|ş|-�w��٘ы���K�����Y����G�h�������i
���s��֞����Ha��w���T%   kvZ�!ʻ�G�:���������u�FlL���ED�����[����ꥷ��Ǘ��Ǉ��ꥺ��z�����|�g/�WэL�1洡���X�훁{&�5��Ⲩ��i��K�FE��񁕋T˥�]���-x#ǋ�ջ�"ͻ��r,ˍb����m�Y��}���=P���*)J��R��+@)����:ս$!4A����s�(��iEC�p���(  _�������mv��^����EG�W�c_���<W���<W���S��c�}�*�<�U0�l1�7-^=��płI��������Q�ƚR�M�^4�;{�{.��7E&�\:I��֛����Y�O^��>ldbW�i�o�-���[v��-[�n[6o�1��1�O��ˇ���4�C��
+B�R�(�+@)J�+J�  �Ҵ*T����Tˆ�(�	@  �6D����꧗��<��y{+�yz�_G��^����EEz�⾪x���blt���ld�^���<ex<���łt�y��u�5 �IDn�k?�}$̱�ih���I���e;ܭO/MO�~K�x��c�Rջ��j��ի֌||�@��[^U�_��Ӳ✎����)�.N�������q9�G�r6�·wé�m�Y��qZ���ݦ��j���N�g��;c����,�J   ��²/_N��+C�R�C����p��S�}T�_C��<.u��*���κ���a��0�������gW����S�}Qh�����<�Х=V<�5�O*��Z� ����ݫ֣�l�}��y�vܶ�ݶY�v��]�W�A��Gw��f�j6z�Gw:��̵�?�s����C���޿!iM�T�]�d���.���}X/0�~��a�sJ�y�?@��c�C&p�)ܸwq�H�  ���df���������z���)�e{�p�j��
���S����Ʊ��^i�����F�ǜű}��+TR�TR� x�\S�EQE@  �Zm\�Z���o��%�w<Koǻe�W-%Pˤ�M���'΁�&^!��7��#�l���9x�5��T�õ8����N,��N+Z�8��.oI�E��t��y��ϭ�V�).�u]��l���Ӹ����(  3��U�Ί��=5�<�/^�WkU�B�Ԣ�<�"�C�j)JԦ>F���#������_���W2��^|�kQEUEP��E,z�^^�}�=��\��EŻ�EE|��x�s�b�<�\�-�w-��ܶZ�z�X���\-.�E/�;(ѤX���� 4�$wH�3�8`��8`����T�5�T�Lц�l���l�D�xwq�R%   be�Y�zv�i�x����=UzzkZ�^�Q�����y�E5���i/&ڏK���=�ѕ�<�
*(�(��v�S��UV��{���ǯ^�Sڴ���~}���x[~=�-۹n-��l�f혱�����>v�Y��ľ�#�0����2�_5*�=)C��J�*�R�*��JP��R��R�"�,�&V-��;��2�D�  \�[4U��4�B�C���Zԥj�T
��Z�/c�}R�֨�=+�ը��xk6�?�������7� TR���ޥc�Ղ���y=xz-{�S��O~=y<y��<۹h�n嵵�ݸ�oݺ�b�λ'Y�����|�ȗ�L"��Y����{�Ei�*R�� P V�*�PVbCR�Z*;���D�  l�d��� T�1.^��n�J�R�TR�E��%���t��%a��Y��0�{�\3�����_��ET ���f��z�}E-��ۡZz�J��֚�lJ.�d3[�vn�ܥ(�~�m�-�wl�-���m{�Zǽ���Ovs|aebKIlCc�͗�n]�.�5��8�^iU�QG�yz^��Z�^�)Z�V���y�lgv^1'<ZE)R�Ç��H�  ����
```

======================================================================
## 会话 406
**请求**:
```
POST https://api.kurobbs.com/user/followUser HTTP/1.1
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
Content-Length: 66
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

followUserId=10029388&operateType=1&geeTestData=&followSource=1003
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": false,
    "isFollow": 1,
    "success": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "bf5a9e52-1dbb-40b2-b406-bdc16ae1ec80"
}
```

======================================================================
## 会话 407
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394647628",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "969a01d6-4f8e-41e3-b2e1-a4e480377dfa"
}
```

======================================================================
## 会话 408
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "d357c00e-d2a2-463e-bd66-0dd74aad5e8f"
}
```

======================================================================
## 会话 409
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 1,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "4026",
      "collectionCount": 24,
      "commentCount": 34,
      "createTimestamp": "1797002650000",
      "gameForumId": 12,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 1,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue.svg",
        "h5Sort": 4,
        "id": 12,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "攻略",
        "rangeDay": 42,
        "sort": 4
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
      "id": "1581089240631578624",
      "ipRegion": "广东",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "广东",
      "lastEditorTime": "2026-12-12 01:06",
      "likeCount": 2601,
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "✨前瞻兑换码：",
              "type": 1
            }
          ],
          "content": "✨前瞻兑换码：",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "NEWFEDERATION",
              "type": 1
            }
          ],
          "content": "NEWFEDERATION",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "CHAPTEROFTHEYEAR",
              "type": 1
            }
          ],
          "content": "CHAPTEROFTHEYEAR",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "MECHREADY",
              "type": 1
            }
          ],
          "content": "MECHREADY",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 4,
          "imgHeight": 30,
          "imgWidth": 345,
          "url": "https://prod-alicdn-community.kurobbs.com/postBanner/1676361604531109644.png"
        },
        {
          "children": [
         
```

======================================================================
## 会话 410
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "a15db67c-78d7-46bf-b524-bd34d1f94b94"
}
```

======================================================================
## 会话 411
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              }
            ],
            "content": "_[/喜欢]_[/喜欢]_[/喜欢]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581089462799667200",
        "commentTime": "12-11",
        "floor": 1,
        "ipRegion": "安徽",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 14,
        "replyCount": 5,
        "replyVos": [
          {
            "createTime": 1797002729000,
            "hasBlock": false,
            "ipRegion": "广东",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 1,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                "children": [
                  {
                    "content": "好快",
                    "type": 1
                  },
                  {
                    "content": "_[/抖]",
                    "target": "1796612920027113",
                    "type": 2
                  }
                ],
                "content": "好快_[/抖]",
                "contentType": 1,
                "imgHeight": 0,
                "imgWidth": 0
              }
            ],
            "replyContentStr": "好快_[/抖]",
            "replyId": "1581089575238213632",
            "replyTime": "12-11",
            "reviewStatus": 1,
            "toUserId": "31848352",
            "toUserName": "拾七七呀",
            "userHeadCode": "159",
            "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
            "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
            "userId": "18**23",
            "userLevel": 0,
            "userName": "西**莉"
          },
          {
            "createTime": 1797002769000,
            "hasBlock": false,
            "ipRegion": "安徽",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 0,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                
```

======================================================================
## 会话 412
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394668154",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "89d0c1c7-8934-4810-9c0b-aa07c2b49d49"
}
```

======================================================================
## 会话 413
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "0df181f1-007c-444b-8966-c11070e88ee1"
}
```

======================================================================
## 会话 414
**请求**:
```
POST https://api.kurobbs.com/forum/getPostDetail HTTP/1.1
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
Content-Length: 60
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activityId": "",
    "gameId": 3,
    "isCollect": 0,
    "isFollow": 1,
    "isLike": 0,
    "postDetail": {
      "appealing": false,
      "auditView": false,
      "browseCount": "4026",
      "collectionCount": 24,
      "commentCount": 34,
      "createTimestamp": "1797002650000",
      "gameForumId": 12,
      "gameForumVo": {
        "askSource": 0,
        "filterOfficalUserIds": "10012001,10013002,10381395,10381279",
        "forumDataType": 3,
        "forumListShowType": 1,
        "forumSearchType": 1,
        "forumType": 1,
        "forumUiType": 1,
        "gameId": 3,
        "h5ActiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue-active.svg",
        "h5InactiveUrl": "https://prod-alicdn-community.kurobbs.com/game/forum/mc/gonglue.svg",
        "h5Sort": 4,
        "id": 12,
        "isOfficial": 0,
        "isSpecial": 0,
        "name": "攻略",
        "rangeDay": 42,
        "sort": 4
      },
      "gameId": 3,
      "gameName": "鸣潮",
      "headCodeUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
      "headFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
      "id": "1581089240631578624",
      "ipRegion": "广东",
      "isAiContent": false,
      "isCopyright": true,
      "isDown": false,
      "isElite": 0,
      "isHide": false,
      "isLock": 0,
      "isMine": 0,
      "isOfficial": 0,
      "isRecommend": 1,
      "isTop": 0,
      "isTransCode": false,
      "lastEditIpRegion": "广东",
      "lastEditorTime": "2026-12-12 01:06",
      "likeCount": 2601,
      "playCount": 1,
      "postContent": [
        {
          "children": [
            {
              "content": "✨前瞻兑换码：",
              "type": 1
            }
          ],
          "content": "✨前瞻兑换码：",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "NEWFEDERATION",
              "type": 1
            }
          ],
          "content": "NEWFEDERATION",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "CHAPTEROFTHEYEAR",
              "type": 1
            }
          ],
          "content": "CHAPTEROFTHEYEAR",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "children": [
            {
              "content": "MECHREADY",
              "type": 1
            }
          ],
          "content": "MECHREADY",
          "contentType": 1,
          "imgHeight": 0,
          "imgWidth": 0
        },
        {
          "contentType": 4,
          "imgHeight": 30,
          "imgWidth": 345,
          "url": "https://prod-alicdn-community.kurobbs.com/postBanner/1676361604531109644.png"
        },
        {
          "children": [
         
```

======================================================================
## 会话 415
**请求**:
```
POST https://api.kurobbs.com/user/emoji/queryUsage HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "761c8cda-6d8f-43af-8b71-3f11215c4370"
}
```

======================================================================
## 会话 416
**请求**:
```
POST https://api.kurobbs.com/forum/comment/getPostCommentListV2 HTTP/1.1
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
Content-Length: 84
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

isOnlyPublisher=0&pageIndex=1&pageSize=50&postId=1581089240631578624&showOrderType=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasFilter": false,
    "hasNext": 1,
    "postCommentList": [
      {
        "commentContent": [
          {
            "children": [
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              },
              {
                "content": "_[/喜欢]",
                "target": "1730950649185266",
                "type": 2
              }
            ],
            "content": "_[/喜欢]_[/喜欢]_[/喜欢]",
            "contentType": 1,
            "imgHeight": 0,
            "imgWidth": 0
          }
        ],
        "commentId": "1581089462799667200",
        "commentTime": "12-11",
        "floor": 1,
        "ipRegion": "安徽",
        "isFollow": 0,
        "isLike": 0,
        "isMine": 0,
        "isOfficial": 0,
        "isPublisher": 0,
        "likeCount": 14,
        "replyCount": 5,
        "replyVos": [
          {
            "createTime": 1797002729000,
            "hasBlock": false,
            "ipRegion": "广东",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 1,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                "children": [
                  {
                    "content": "好快",
                    "type": 1
                  },
                  {
                    "content": "_[/抖]",
                    "target": "1796612920027113",
                    "type": 2
                  }
                ],
                "content": "好快_[/抖]",
                "contentType": 1,
                "imgHeight": 0,
                "imgWidth": 0
              }
            ],
            "replyContentStr": "好快_[/抖]",
            "replyId": "1581089575238213632",
            "replyTime": "12-11",
            "reviewStatus": 1,
            "toUserId": "31848352",
            "toUserName": "拾七七呀",
            "userHeadCode": "159",
            "userHeadFrameUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20261202/a0a42b5951774162a96848732ec3361d20261202.png",
            "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/aki/feibi.png",
            "userId": "18**23",
            "userLevel": 0,
            "userName": "西**莉"
          },
          {
            "createTime": 1797002769000,
            "hasBlock": false,
            "ipRegion": "安徽",
            "isFollow": 0,
            "isLike": 0,
            "isMine": 0,
            "isOfficial": 0,
            "isPublisher": 0,
            "likeCount": 14,
            "postCommentId": "1581089462799667200",
            "postCommentReplayId": "0",
            "replyContent": [
              {
                
```

======================================================================
## 会话 420
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394907436",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "e0b637c6-7ec9-4d49-a240-df10fe7a46a2"
}
```

======================================================================
## 会话 421
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5727c69b-7606-485a-9aa5-ce307b6f8812"
}
```

======================================================================
## 会话 422
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "0aee2fb1-0582-42ac-b7b9-7b4923911b49"
}
```

======================================================================
## 会话 423
**请求**:
```
POST https://api.kurobbs.com/user/notice/enterTab HTTP/1.1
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
Content-Length: 6
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

type=3
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "ec1e2d61-0f02-4df7-8817-21d890d4ddec"
}
```

======================================================================
## 会话 424
**请求**:
```
POST https://api.kurobbs.com/forum/dynamic/isRedPoint HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": 1,
  "msg": "请求成功",
  "success": true,
  "traceId": "c1f002cb-ee27-4e8c-acfe-56490580ab5a"
}
```

======================================================================
## 会话 425
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5d176eed-b18e-4c31-a8c1-5e236ed89157"
}
```

======================================================================
## 会话 426
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 83 59 12 11 2F B0 CD 65 C0 B3 6C 0E 9E FD B3 17 DF E0 53 05 CB F3 67 5F A6 F3 D1 21 BD DE A2 97
"Time": 1979/1/29 7:47:15
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 427
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 73 96 99 EA E9 B7 33 A6 19 F0 4C 3F 76 0A 3C 2D 34 99 F7 6F 54 74 55 BF FC AF 95 C3 E0 C8 67 E7
"Time": 2094/9/22 3:01:07
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 428
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 71 D4 8C BF E8 67 0E D6 DE 04 05 CE 23 45 D3 1E 87 09 75 06 FD 3A D4 4B 4D 8A BE D6 F6 08 68 F4
"Time": 2071/11/2 16:14:41
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 429
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394908465",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "2e11d880-5e12-426f-aed8-0f910f11593f"
}
```

======================================================================
## 会话 430
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 12:11:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "c987ba34-696b-4fcd-ba65-9e95083ee405"
}
```

======================================================================
## 会话 431
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 432
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "64c0c850-e5a8-4d27-a046-2886ab39cfc0"
}
```

======================================================================
## 会话 433
**请求**:
```
GET https://api.kurobbs.com/config/dict/getSdkLoginUrl HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "url": "https://pro-cdn-sdk.kurogame.com/pro/sdk_web/index.html#/account_center"
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "9832f13b-cbe0-409a-9ea7-5ca17222622f"
}
```

======================================================================
## 会话 434
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 12:11:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "c5cf506d-dfe2-4dce-a3ac-7114cfd0dd29"
}
```

======================================================================
## 会话 435
**请求**:
```
POST https://api.kurobbs.com/user/sdkLogout HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "8cab61e4-eecd-4440-8c8a-00da670f5260"
}
```

======================================================================
## 会话 436
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 437
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 438
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394912117",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "d084bd90-4901-4ce2-be3b-51d5a28e2413"
}
```

======================================================================
## 会话 439
**请求**:
```
GET https://api.kurobbs.com/forum/app/topic/hotlist?type=2&pageIndex=1&pageSize=20&gameId=3 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "browseCnt": "424516",
      "discussCnt": "17436",
      "remark": "《鸣潮》4.0版本「归于暮乡的旧痂」，12月22日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1796201228499722018.jpg",
      "topicId": "452",
      "topicName": "归于暮乡的旧痂"
    },
    {
      "browseCnt": "191957",
      "discussCnt": "3579",
      "remark": "水牛岩的猫耳淘金客，正在努力成为让大家信任的首领。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973730098310924.jpg",
      "topicId": "446",
      "topicName": "露希尔"
    },
    {
      "browseCnt": "290673",
      "discussCnt": "3879",
      "remark": "旧伊甸的老板，行于黑与白之间的灰色之人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973676182217868.jpg",
      "topicId": "445",
      "topicName": "安娜"
    },
    {
      "browseCnt": "1295521",
      "discussCnt": "32584",
      "remark": "《鸣潮：永明的烬焰》年度篇章12月22日即将开启，敬请期待！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973501652999132.jpg",
      "topicId": "444",
      "topicName": "《鸣潮：永明的烬焰》"
    },
    {
      "browseCnt": "123769",
      "discussCnt": "1519",
      "remark": "欢迎漂泊者参与莉莉表情包征集活动~成功参与活动投稿就有机会获得星声及周边好礼！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794381554998948999.jpg",
      "topicId": "443",
      "topicName": "莉莉表情包"
    },
    {
      "browseCnt": "1421694",
      "discussCnt": "29352",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378493109943740.jpg",
      "topicId": "442",
      "topicName": "3.8版本万象"
    },
    {
      "browseCnt": "1181490",
      "discussCnt": "11092",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378417120457225.jpg",
      "topicId": "441",
      "topicName": "3.8版本攻略"
    },
    {
      "browseCnt": "3067081",
      "discussCnt": "36548",
      "remark": "《鸣潮》3.8版本「旧梦凋零的百合」，11月12日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1793343445021143810.png",
      "topicId": "440",
      "topicName": "旧梦凋零的百合"
    },
    {
      "browseCnt": "2551442",
      "discussCnt": "23777",
      "remark": "被卷进联邦城共鸣者战争的调香师少女，因特殊的共鸣能力，在战争中成为了一名心理疗愈师。温柔的少女无法阻止战争，唯一能做的便是拼尽全力拯救眼前的每一个人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794195518041381211.png",
      "topicId": "435",
      "topicName": "莉莉"
    },
    {
      "browseCnt": "504595",
      "discussCnt": "5928",
      "remark": "《鸣潮》主题剧集「向彼方行」正式启动，敬请期待。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1784267258981523471.png",
      "topicId": "407",
      "topicName": "库洛映迹"
    },
    {
      "browseCnt": "486095",
      "discussCnt": "12034",
      "remark": "美好时光在此驻足，一杯咖啡，一路有你。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1777260684569706995.png",
      "topicId": "3
```

======================================================================
## 会话 440
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394912120",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "9d91ef5c-6eee-496b-a36f-28c7a210b463"
}
```

======================================================================
## 会话 441
**请求**:
```
POST https://api.kurobbs.com/config/index/windows HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "98644fd6-8460-47f8-acd2-3ddd8cb73cfd"
}
```

======================================================================
## 会话 442
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394912126",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "bd46190b-303a-4bf3-a437-fa04827476d8"
}
```

======================================================================
## 会话 443
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 17 49 4B 10 A5 15 AE 90 2C BA DF AA 74 BD 3F 3A 17 C1 1E CB 5F B7 1B BA FF 36 3C 1F 0C 79 3F 7E
"Time": 1978/8/31 7:56:07
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 444
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 99 9B FB A7 02 63 D2 16 BD 15 8A 03 2B 29 66 CA 03 6B C4 55 E5 BD E9 25 11 EF 77 22 DD 27 ED 47
"Time": 2059/4/23 8:47:21
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 445
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 7A D3 51 CD 1C 2C 3F F7 B6 C6 1D 1E 94 44 23 71 BD 02 F6 FD 73 1C 6C 9A 3A 68 A4 B5 E8 B4 47 51
"Time": 2079/2/27 10:50:34
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 446
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 88 EB 50 35 90 62 5C E4 AD 10 81 BB B5 35 7B 47 59 24 DA D5 9D F0 50 61 08 B7 02 3D 8D 58 99 C4
"Time": 1998/5/7 7:00:24
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 447
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 93 65 C6 A8 22 D0 E4 6F 70 C9 97 98 42 27 1F E7 A6 4C EA 84 47 4E 22 8D 5A 83 99 C2 74 5C 22 A7
"Time": 2059/9/24 4:26:59
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 448
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 35 D1 F6 E6 69 4C CC F0 C5 FA 82 AE B0 98 BE 2B 71 D7 69 66 39 54 76 A6 3B D7 D6 78 19 53 8D 17
"Time": 2092/10/16 2:51:33
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 449
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 8B 69 28 EA 38 0B 28 12 5A C5 DA 96 1B 3E AA CC 86 DA 19 27 BA EA 97 F9 BC 2A 28 26 C9 16 31 59
"Time": 2094/6/28 6:43:23
SessionID: 4C 0B 00 00 3D DD 26 76 07 55 FE 30 38 53 E8 B7 18 83 00 2B 07 EE D3 86 89 D6 38 11 2F BD 3C 68
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 450
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 00 30 03 41 C9 9E 9D 11 00 1E 43 1B DB EC 89 02 45 86 5C 60 E3 3A C5 FE B5 48 C7 8C A3 C7 C0 2F
"Time": 2004/7/25 11:58:56
SessionID: AC 49 00 00 53 5A 2F AE 5A D0 98 21 E8 AF 51 18 7C 06 C7 CE 88 CE C6 32 27 3F 20 57 EC 79 0B CC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 451
**请求**:
```
POST https://api.kurobbs.com/config/getAppConfig HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "addressUrl": "https://web-static.kurobbs.com/address-sdk/index.html",
    "eventCalendarUrl": "https://web-static.kurobbs.com/mccalendar/index.html",
    "game3RoleBoxUrl": "https://web-static.kurobbs.com/mcbox/index.html#/mc-role-box",
    "gameConfigList": [
      {
        "gameAllForumList": [
          {
            "forumDataType": 2,
            "id": 2,
            "name": "推荐"
          },
          {
            "forumDataType": 4,
            "id": 18,
            "name": "官方资讯"
          },
          {
            "forumDataType": 3,
            "id": 3,
            "name": "伊甸闲庭"
          },
          {
            "forumDataType": 3,
            "id": 4,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 5,
            "name": "同人图"
          },
          {
            "forumDataType": 3,
            "id": 16,
            "name": "同人文"
          }
        ],
        "gameForumList": [
          {
            "forumDataType": 3,
            "id": 3,
            "name": "伊甸闲庭"
          },
          {
            "forumDataType": 3,
            "id": 4,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 5,
            "name": "同人图"
          },
          {
            "forumDataType": 3,
            "id": 16,
            "name": "同人文"
          }
        ],
        "gameId": 2,
        "gameName": "战双帕弥什",
        "iconUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Haru.png",
        "productId": "G148"
      },
      {
        "gameAllForumList": [
          {
            "forumDataType": 2,
            "id": 9,
            "name": "推荐"
          },
          {
            "forumDataType": 4,
            "id": 19,
            "name": "官方资讯"
          },
          {
            "forumDataType": 3,
            "id": 10,
            "name": "今州茶馆"
          },
          {
            "forumDataType": 3,
            "id": 12,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 15,
            "name": "新手"
          },
          {
            "forumDataType": 3,
            "id": 11,
            "name": "同人"
          },
          {
            "forumDataType": 3,
            "id": 17,
            "name": "Cosplay"
          }
        ],
        "gameForumList": [
          {
            "forumDataType": 3,
            "id": 10,
            "name": "今州茶馆"
          },
          {
            "forumDataType": 3,
            "id": 12,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 15,
            "name": "新手"
          },
          {
            "forumDataType": 3,
            "id": 11,
            "name": "同人"
          },
          {
            "forumDataType": 3,
            "id": 17,
            "name": "Cosplay"
          }
        ],
        "gameId": 3,
        "gameName": "鸣潮",
        "ico
```

======================================================================
## 会话 452
**请求**:
```
POST https://api.kurobbs.com/config/index/windows HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "d002c443-5a73-46f3-b57a-3bf8b9d3014f"
}
```

======================================================================
## 会话 453
**请求**:
```
POST https://api.kurobbs.com/forum/companyEvent/findEventList HTTP/1.1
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
Content-Length: 50
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

pageNo=1&pageSize=4&gameId=3&queryEventTypes=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "hasNextPage": true,
    "list": [
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/289bd8ea4e924494bb0f3ba776dd390520261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797303600000,
        "gameId": 3,
        "id": "6387",
        "postId": "1582124337346482176",
        "postTitle": "《鸣潮》特别影像记录 | 铸就明日 ",
        "publishTime": 1797303600000,
        "shelveTime": 1797303600000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/291fff68c8f54d348dca0858ba3c0c5320261214.jpg",
        "eventType": 2,
        "firstPublishTime": 1797332400000,
        "gameId": 3,
        "id": "6385",
        "postId": "1582119544850018304",
        "postTitle": "权欲之路",
        "publishTime": 1797332400000,
        "shelveTime": 1797332400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/76792436dad9457fa7c5c2f82018c42a20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797330600000,
        "gameId": 3,
        "id": "6382",
        "postId": "1582057661055475712",
        "postTitle": "严正声明",
        "publishTime": 1797330600000,
        "shelveTime": 1797307200000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/be444f546fa54cac949ed7e969a95e6e20261214.png",
        "eventType": 2,
        "firstPublishTime": 1797303900000,
        "gameId": 3,
        "id": "6379",
        "postId": "1582056456972115968",
        "postTitle": "《寰宇人类注疏：纪世通鉴》——新联邦序篇 其二",
        "publishTime": 1797303900000,
        "shelveTime": 1797303900000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/window/41525db28bea4d62b428a2880f0ae1a120261214.jpeg",
        "eventType": 2,
        "firstPublishTime": 1797386400000,
        "gameId": 3,
        "id": "6373",
        "postId": "1582048617203466240",
        "postTitle": "(๑˙³˙๑)*⁾⁾⁾⁾⁾⁾",
        "publishTime": 1797386400000,
        "shelveTime": 1797386400000,
        "showType": 1
      },
      {
        "coverUrl": "https://prod-alicdn-community.kurobbs.com/forum/ae7519453a884823b93dae3fdcef6f9820261214.jpg",
        "eventType": 3,
        "firstPublishTime": 1797300000000,
        "gameId": 3,
        "id": "6372",
        "postId": "1582047982328057856",
        "postTitle": "《鸣潮》4.0版本更新维护预告",
        "publishTime": 1797300000000,
        "shelveTime": 1797300000000,
        "showType": 1
      }
    ]
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "63f038b5-946f-4f09-8a68-a258ed17f0d2"
}
```

======================================================================
## 会话 454
**请求**:
```
POST https://api.kurobbs.com/forum/getBannerList HTTP/1.1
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
Content-Length: 18
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=0&gameId=3
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "appForce": false,
      "bannerType": 1,
      "contentType": 1,
      "gameId": 3,
      "h5Url": "",
      "id": 2587,
      "isNeedToken": 1,
      "msg": "《鸣潮：永明的烬焰》PV｜Time to Dream",
      "name": "4.0OP",
      "param": {
        "postId": "1580904425705803776"
      },
      "postId": "1580904425705803776",
      "postTitle": "《鸣潮：永明的烬焰》PV｜Time to Dream",
      "sourceType": 2,
      "toAppAndroid": "com.kuro.time.home.ui.activity.PostDetailActivity",
      "toAppIOS": "page=openbox://home/post/postDetail&postId=1580904425705803776",
      "url": "https://prod-alicdn-community.kurobbs.com/window/399b68ca09ec4c19943cd43c2de2375d20261211.png"
    },
    {
      "appForce": false,
      "bannerType": 1,
      "contentType": 1,
      "gameId": 3,
      "h5Url": "",
      "id": 2588,
      "isNeedToken": 1,
      "msg": "《鸣潮》版本前瞻 | 4.0版本内容前瞻",
      "name": "4.0前瞻长图",
      "param": {
        "postId": "1580965852647227392"
      },
      "postId": "1580965852647227392",
      "postTitle": "《鸣潮》版本前瞻 | 4.0版本内容前瞻",
      "sourceType": 2,
      "toAppAndroid": "com.kuro.time.home.ui.activity.PostDetailActivity",
      "toAppIOS": "page=openbox://home/post/postDetail&postId=1580965852647227392",
      "url": "https://prod-alicdn-community.kurobbs.com/window/61f17755f9c84e1aa7bd688f5b4758fd20261211.jpeg"
    },
    {
      "appForce": false,
      "bannerType": 1,
      "contentType": 1,
      "gameId": 3,
      "h5Url": "",
      "id": 2564,
      "isNeedToken": 1,
      "msg": "档案回顾 | 苍翎响远音——秧秧·玄翎",
      "name": "秧秧复刻长图",
      "param": {
        "postId": "1574392301280690176"
      },
      "postId": "1574392301280690176",
      "postTitle": "档案回顾 | 苍翎响远音——秧秧·玄翎",
      "sourceType": 2,
      "toAppAndroid": "com.kuro.time.home.ui.activity.PostDetailActivity",
      "toAppIOS": "page=openbox://home/post/postDetail&postId=1574392301280690176",
      "url": "https://prod-alicdn-community.kurobbs.com/window/0f8039c3606844bfb979181593b1160120261130.jpg"
    },
    {
      "appForce": false,
      "bannerType": 1,
      "contentType": 1,
      "gameId": 3,
      "h5Url": "",
      "id": 2565,
      "isNeedToken": 1,
      "msg": "档案回顾 | 宴江山——穗穗",
      "name": "穗穗复刻长图",
      "param": {
        "postId": "1574393529410326528"
      },
      "postId": "1574393529410326528",
      "postTitle": "档案回顾 | 宴江山——穗穗",
      "sourceType": 2,
      "toAppAndroid": "com.kuro.time.home.ui.activity.PostDetailActivity",
      "toAppIOS": "page=openbox://home/post/postDetail&postId=1574393529410326528",
      "url": "https://prod-alicdn-community.kurobbs.com/window/7562980110344d2e9dc3d9b2b392e75320261130.jpg"
    },
    {
      "appForce": false,
      "bannerType": 1,
      "contentType": 1,
      "gameId": 3,
      "h5Url": "",
      "id": 2566,
      "isNeedToken": 1,
      "msg": "《鸣潮》3.8版本近期活动汇总",
      "name": "下半活动长图",
      "param": {
        "postId": "1574794063759028224"
      },
      "postId": "157479406375902
```

======================================================================
## 会话 455
**请求**:
```
GET https://api.kurobbs.com/forum/app/topic/hotlist?type=2&pageIndex=1&pageSize=20&gameId=3 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "browseCnt": "424516",
      "discussCnt": "17436",
      "remark": "《鸣潮》4.0版本「归于暮乡的旧痂」，12月22日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1796201228499722018.jpg",
      "topicId": "452",
      "topicName": "归于暮乡的旧痂"
    },
    {
      "browseCnt": "191957",
      "discussCnt": "3579",
      "remark": "水牛岩的猫耳淘金客，正在努力成为让大家信任的首领。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973730098310924.jpg",
      "topicId": "446",
      "topicName": "露希尔"
    },
    {
      "browseCnt": "290673",
      "discussCnt": "3879",
      "remark": "旧伊甸的老板，行于黑与白之间的灰色之人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973676182217868.jpg",
      "topicId": "445",
      "topicName": "安娜"
    },
    {
      "browseCnt": "1295521",
      "discussCnt": "32584",
      "remark": "《鸣潮：永明的烬焰》年度篇章12月22日即将开启，敬请期待！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973501652999132.jpg",
      "topicId": "444",
      "topicName": "《鸣潮：永明的烬焰》"
    },
    {
      "browseCnt": "123769",
      "discussCnt": "1519",
      "remark": "欢迎漂泊者参与莉莉表情包征集活动~成功参与活动投稿就有机会获得星声及周边好礼！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794381554998948999.jpg",
      "topicId": "443",
      "topicName": "莉莉表情包"
    },
    {
      "browseCnt": "1421694",
      "discussCnt": "29352",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378493109943740.jpg",
      "topicId": "442",
      "topicName": "3.8版本万象"
    },
    {
      "browseCnt": "1181490",
      "discussCnt": "11092",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378417120457225.jpg",
      "topicId": "441",
      "topicName": "3.8版本攻略"
    },
    {
      "browseCnt": "3067081",
      "discussCnt": "36548",
      "remark": "《鸣潮》3.8版本「旧梦凋零的百合」，11月12日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1793343445021143810.png",
      "topicId": "440",
      "topicName": "旧梦凋零的百合"
    },
    {
      "browseCnt": "2551442",
      "discussCnt": "23777",
      "remark": "被卷进联邦城共鸣者战争的调香师少女，因特殊的共鸣能力，在战争中成为了一名心理疗愈师。温柔的少女无法阻止战争，唯一能做的便是拼尽全力拯救眼前的每一个人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794195518041381211.png",
      "topicId": "435",
      "topicName": "莉莉"
    },
    {
      "browseCnt": "504595",
      "discussCnt": "5928",
      "remark": "《鸣潮》主题剧集「向彼方行」正式启动，敬请期待。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1784267258981523471.png",
      "topicId": "407",
      "topicName": "库洛映迹"
    },
    {
      "browseCnt": "486095",
      "discussCnt": "12034",
      "remark": "美好时光在此驻足，一杯咖啡，一路有你。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1777260684569706995.png",
      "topicId": "3
```

======================================================================
## 会话 456
**请求**:
```
GET https://api.kurobbs.com/forum/app/topic/hotlist?type=2&pageIndex=1&pageSize=20&gameId=3 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "browseCnt": "424516",
      "discussCnt": "17436",
      "remark": "《鸣潮》4.0版本「归于暮乡的旧痂」，12月22日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1796201228499722018.jpg",
      "topicId": "452",
      "topicName": "归于暮乡的旧痂"
    },
    {
      "browseCnt": "191957",
      "discussCnt": "3579",
      "remark": "水牛岩的猫耳淘金客，正在努力成为让大家信任的首领。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973730098310924.jpg",
      "topicId": "446",
      "topicName": "露希尔"
    },
    {
      "browseCnt": "290673",
      "discussCnt": "3879",
      "remark": "旧伊甸的老板，行于黑与白之间的灰色之人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973676182217868.jpg",
      "topicId": "445",
      "topicName": "安娜"
    },
    {
      "browseCnt": "1295521",
      "discussCnt": "32584",
      "remark": "《鸣潮：永明的烬焰》年度篇章12月22日即将开启，敬请期待！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973501652999132.jpg",
      "topicId": "444",
      "topicName": "《鸣潮：永明的烬焰》"
    },
    {
      "browseCnt": "123769",
      "discussCnt": "1519",
      "remark": "欢迎漂泊者参与莉莉表情包征集活动~成功参与活动投稿就有机会获得星声及周边好礼！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794381554998948999.jpg",
      "topicId": "443",
      "topicName": "莉莉表情包"
    },
    {
      "browseCnt": "1421694",
      "discussCnt": "29352",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378493109943740.jpg",
      "topicId": "442",
      "topicName": "3.8版本万象"
    },
    {
      "browseCnt": "1181490",
      "discussCnt": "11092",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378417120457225.jpg",
      "topicId": "441",
      "topicName": "3.8版本攻略"
    },
    {
      "browseCnt": "3067081",
      "discussCnt": "36548",
      "remark": "《鸣潮》3.8版本「旧梦凋零的百合」，11月12日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1793343445021143810.png",
      "topicId": "440",
      "topicName": "旧梦凋零的百合"
    },
    {
      "browseCnt": "2551442",
      "discussCnt": "23777",
      "remark": "被卷进联邦城共鸣者战争的调香师少女，因特殊的共鸣能力，在战争中成为了一名心理疗愈师。温柔的少女无法阻止战争，唯一能做的便是拼尽全力拯救眼前的每一个人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794195518041381211.png",
      "topicId": "435",
      "topicName": "莉莉"
    },
    {
      "browseCnt": "504595",
      "discussCnt": "5928",
      "remark": "《鸣潮》主题剧集「向彼方行」正式启动，敬请期待。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1784267258981523471.png",
      "topicId": "407",
      "topicName": "库洛映迹"
    },
    {
      "browseCnt": "486095",
      "discussCnt": "12034",
      "remark": "美好时光在此驻足，一杯咖啡，一路有你。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1777260684569706995.png",
      "topicId": "3
```

======================================================================
## 会话 457
**请求**:
```
POST https://api.kurobbs.com/config/index/windows HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "4f09ffaa-ff36-49da-93d3-b312fab1ffe3"
}
```

======================================================================
## 会话 458
**请求**:
```
POST https://api.kurobbs.com/forum/list HTTP/1.1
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
Content-Length: 95
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0

forumId=9&gameId=3&pageIndex=1&pageSize=20&searchType=3&timeType=0&topicId=0&needToolCard=false
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "group": "default",
    "hasNext": 1,
    "hotTopics": [],
    "postList": [
      {
        "browseCount": "9845",
        "commentCount": 18,
        "createTimestamp": "1792763713000",
        "gameForumId": 10,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 1,
        "identifyNames": "库洛游戏官方周边品牌账号",
        "imgContent": [
          {
            "imgHeight": 2620,
            "imgWidth": 1440,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/357018cf567d4d7aa0c68720332e5f6220261024.jpg"
          }
        ],
        "imgCount": 1,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 11392,
        "newIdentifyNames": [
          "库洛游戏官方周边品牌账号"
        ],
        "postContent": "[{\"imgWidth\":0,\"children\":[{\"type\":1,\"content\":\"10月25日10:00，库库会员日开启！\"}],\"imgHeight\":0,\"contentType\":1,\"content\":\"10月25日10:00，库库会员日开启！\"}]",
        "postId": "1563309851522600960",
        "postTitle": "库库会员日即将开启，权益加码，福袋上新！",
        "postType": 1,
        "reviewStatus": 1,
        "showTime": "10-24",
        "topicList": [
          {
            "postId": "1563309851522600960",
            "topicId": 278,
            "topicName": "库**边"
          },
          {
            "postId": "1563309851522600960",
            "topicId": 205,
            "topicName": "周边"
          }
        ],
        "userHeadUrl": "https://prod-alicdn-community.kurobbs.com/newHead/offical/zhoubian02.png",
        "userId": "10**01",
        "userLevel": 0,
        "userName": "库**边"
      },
      {
        "browseCount": "46481",
        "commentCount": 111,
        "createTimestamp": "1773288274000",
        "gameForumId": 10,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 1,
        "identifyNames": "库洛游戏官方周边品牌账号",
        "imgContent": [
          {
            "imgHeight": 4000,
            "imgWidth": 7111,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/deca24dd63f14b88a19cef0dc803c3d120260312.jpg"
          },
          {
            "imgHeight": 4000,
            "imgWidth": 7111,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/fb337d3567354f11a332727b4fe5069b20260312.jpg"
          }
        ],
        "imgCount": 2,
        "ipRegion": "地点未知",
        "isFollow": 0,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 45437,
        "newIdentifyNames": [
          "库洛游戏官方周边品牌账号"
        ],
        "postContent": "[{\"imgWidth\":0,\"children\":[{\"type\":1,\"content\":\"\\\"流风冠冕，已没入汪洋。你，就是呼唤这把剑的人吗？\\\"\",\"target\":\"\"}],\"imgHeight\":0,\"contentType\":1,\"content\":\"\\\"流风冠冕，已没入汪洋。你，就是呼唤这把剑的人吗？\\\"\"}]",
        "postId": "1481623941257543680",
        "postTitle": "鸣潮丨卡提希娅手办&雕像企划公开！",
        "postType": 1,
     
```

======================================================================
## 会话 459
**请求**:
```
GET https://api.kurobbs.com/config/domain/whiteListV2 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "domainList": [
      "punishing7th.zspms-game.com",
      "bnb.kurogames.com",
      "kuromc4p0event2610.test.modiarts.com",
      "10.100.80.2",
      "newfederation.kurogames-global.com",
      "kuromc3p8imsteamgalgame2609.test.modiarts.com",
      "diersuola.kurogames-global.com",
      "punishinghomeward.zspms-game.com",
      "mc2-act.kurogames-global.com",
      "mc1-act.kurogames-global.com",
      "jianxian.kurogames-global.com",
      "b23.tv",
      "web-static.kurobbs.com",
      "music-h5.zspms-game.com",
      "pgrconcert.kurogames-global.com",
      "https://detail.damai.cn/item.htm?id=1058699220098",
      "act.qzone.qq.com",
      "pay.kurogames.com",
      "2ndanniversary.kurogames-global.com",
      "wuwa-act.kurogames-global.com",
      "fxxrgyh.kurogames-global.com",
      "wmtwdxk.kurogames-global.com",
      "mc-act.kurogames-global.com",
      "scsa.kurogames-global.com",
      "punishing6th.zspms-game.com",
      "www.bilibili.com",
      "zhlnxt.kurogames-global.com",
      "ynyx.kurogames-global.com",
      "pnsreflections.kurogames-global.com",
      "www.nvidia.cn",
      "punishing-xlhj.zspms-game.com",
      "mcseptimont.kurogames-global.com",
      "mc.kurogames.com/echoesofreciprocaltides",
      "zanixiaban.kurogames-global.com",
      "mc-carnival.kurogames-global.com",
      "live.bilibili.com",
      "pan.baidu.com",
      "poisonmc.kurogames-global.com",
      "shop.m.taobao.com",
      "kurogames.tmall.com",
      "mc-echoes.kurogames-global.com",
      "punishing5th.zspms-game.com",
      "kurobbs.com",
      "pulaodessert.zspms-game.com",
      "wiki.kurobbs.com",
      "incomingcall.zspms-game.com",
      "webevent-ehcoes-mc.kurogames-global.com",
      "mc.kurogames.com",
      "webevent-zhounianqiandao.kurobbs.com",
      "webevent-zhounianshuju.kurobbs.com",
      "webevent-tea-mc.kurobbs.com",
      "lunaffl.kurogame.com",
      "mc.kurogame.com",
      "survey.kurogame.com",
      "www.kurobbs.com",
      "www.wjx.top",
      "pro-cdn-sdk.kurogame.com",
      "bilibili.com"
    ],
    "jsWhiteList": [
      "poisonmc.kurogames-global.com",
      "pgrconcert.kurogames-global.com",
      "incomingcall.zspms-game.com",
      "kuromc3p8imsteamgalgame2609.test.modiarts.com",
      "www.bilibili.com",
      "webevent-zhounianqiandao.kurobbs.com",
      "music-h5.zspms-game.com",
      "webevent-ehcoes-mc.kurogames-global.com",
      "fxxrgyh.kurogames-global.com",
      "jianxian.kurogames-global.com",
      "live.bilibili.com",
      "zanixiaban.kurogames-global.com",
      "wuwa-act.kurogames-global.com",
      "pnsreflections.kurogames-global.com",
      "webevent-tea-mc.kurobbs.com",
      "www.kurobbs.com",
      "mc.kurogames.com/echoesofreciprocaltides",
      "mc-carnival.kurogames-global.com",
      "pan.baidu.com",
      "kuromc4p0event2610.test.modiarts.com",
      "mc-act.kurogames-global.com",
      "act.qzone.qq.com",
      "pay.kurogames.com",
      "scsa.kur
```

======================================================================
## 会话 460
**请求**:
```
POST https://api.kurobbs.com/config/getGameWiki HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "gameWikiVoMap": {
      "2": [
        {
          "appForce": true,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650722998491850.png",
          "id": 15,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/events2.0/index.html#/zs-month-sign/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650726487529121.png",
          "wikiName": "每日补给",
          "wikiType": 2
        },
        {
          "appForce": true,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650734258953509.png",
          "id": 35,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/pns-box/index.html#/pns-role-box",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650736533125915.png",
          "wikiName": "作战数据",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650748049765287.png",
          "id": 48,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://wiki.kurobbs.com/pns/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650750307610677.png",
          "wikiName": "WIKI",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650756386775471.png",
          "id": 73,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/pns-tool-team-reco/index.html#/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650758765290547.png",
          "wikiName": "编队推荐",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650764715392799.png",
          "id": 72,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://wiki.kurobbs.com/pns/item/1327338440091525120",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650766928563715.png",
          "wikiName": "萌新入门",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/17876507722358
```

======================================================================
## 会话 461
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797394912380",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "79525c2d-35fb-4fed-830f-4e64ccbc686e"
}
```

======================================================================
## 会话 462
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/headCode/akijueyuan.jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� Exif  II*            �� Ducky     P  ��+http://ns.adobe.com/xap/1.0/ <?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?> <x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="Adobe XMP Core 5.3-c011 66.145661, 2012/02/06-14:56:27        "> <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"> <rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/" xmlns:stRef="http://ns.adobe.com/xap/1.0/sType/ResourceRef#" xmp:CreatorTool="Adobe Photoshop CS6 (Windows)" xmpMM:InstanceID="xmp.iid:773173A2DF7411EEBF1BB15C7C7A4D83" xmpMM:DocumentID="xmp.did:773173A3DF7411EEBF1BB15C7C7A4D83"> <xmpMM:DerivedFrom stRef:instanceID="xmp.iid:773173A0DF7411EEBF1BB15C7C7A4D83" stRef:documentID="xmp.did:773173A1DF7411EEBF1BB15C7C7A4D83"/> </rdf:Description> </rdf:RDF> </x:xmpmeta> <?xpacket end="r"?>�� Adobe d�   �� � 		

					�� �� �� �            	
               !1AQ"aq2��BR#�b3��r�CS$���s4%	�cd5დ�D&��£T'҄7    !1AQaq�"2𑡱���B�Rbr#3������C4�S$��   ? ��@�  4 h �|����1��"YXR��]c(��K;��98�x��=�\�_ܮܞ�N�^in����F$~�,�e��ZLh짥�)H�^{)�N�Տ6�+��IVԯ�~�`J����Vԯ�~�`J����V]��l���W(�j�W\Y�-L�ac��}��N���;�exC9s�s|1���U�ܞ�)��%4;\@���ϣ��f��>(� 7�]�����\�Ak��o��k<�.v��aΌ��N ��I�=��{7�z
pi���ߩ@4 h܉��e�k��R���̎�ҹV�u$(v�>�Pw�duD�+P_��� ���m�JQ*$��R}�EG�*{�F��5�&�tOW�!$�9%Ē������� w�d�/�����_x�z�j��}��� �W�?^���}���2����*��^�����w(�S��f��k@eԯ�~�2��_x�z*�:���ע��c=�33��)����	=�#�˭�}]��}�<�W�EHw�^�J��*M����V�j����
�
�H��k���  4 h ��@�  4 h ��@�  4 h ��@�  4 h ��@� Dۛ��	b�����
~�-<zҠEy^����[�OYz��K��J�.��{ET����Bi	i���HJR8 pד�� ��@�  ��)$)$�C� @�7#ۙodxc6���F݃�sd��&%S���%
���E�wzu�`�����(�e����w�[�ljh�k�"�U:\i��q��<[q�U+I��{K�����[uOڏ�����6� V[L�d��:�Wƭ8�o���T����	Xڇͪ���I��J84�.$i�dA�םRo�Z"�<A�:e�Q�	��7y�ͱ,���[�7JxH<^����y����@������k�.=�7?x�ǰ�:��O!C@��|ˬ��Ϟ�#�s�l���_��g�kG����BT��;f�����%��a�ؖ�Zi3ې�6{�*q�S�Gj:GP�N�6ƃO����1R�����k�� N
ۆpaK]��\#�C.�܄����R�����u���S�f�S��ʼEa�$T�&ׇ�6	��'X��������=�B#~��.*m�� {-@����5K�OUw�����/r½���,q�l��ǐgf;�q���d���.M��0����-�N�$5�_��4���)�rU��IGxnK��� m0kn�m����-�e��3�P�"����{�G�u�F<��IP|iE  4 h ��@�  4 h ��@�  4 h ��@�  4 h ��@�  �w;��^ﷴ<$5p���9|�BXi {ҥ{μc����ȾUؿ�EQ��4 h ��@�   ���&�ͮ�dg0���]�m;�gl�#�{e	�0(	�ߋ�@�K�o�=�I���>}�w�:�۳�]fK,Ɍ�$G������)B�R��TA�#^��j��mҁS6-i�O�|���=�˛:y�-�5��:����]��S܉b�'�L(h ���K���M��%��IR�
�hk�0�b8�����,��������� U?P���M��v�w��P-ax�jlI��zB���$�&������Ui?�n_6(�i�b4��Xn3�����s��k�Q(�D�,>@g��(�i�"	4��{4�
�z�#t}U`��	m�Oӽ��9yW�� {e�lѨ>�M�d�ҏ�56��=�-�T]�2��OZ��  4 h ��@�  4 h ��@� 
```

======================================================================
## 会话 463
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/357018cf567d4d7aa0c68720332e5f6220261024.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �� ��              ��            ��    ���t��1�[�5LbbmV���bbbR�11!0��f	@�������1�LLLLJH$C��q��&&&&$5�L�pF�.  I�j�dNi�LgY˓w>���H^��sڑ)�H��JL�$A"D"`�%0����LFQ8�Ja�5�\��I�&6�	!�������dHBJ��l�������Z���IA(��R�L$�	��c8�f%0��	a:ZȐw��Ĉ���^�#�^������ ���^�����[["bY�a1����C�%��&PH�HL�&2� 1� c  �$��G��;\]:���Cjy� ��i������V�w�}��D���������$�IB&8�7������玑LU�����?���,eP�!�L� e��Ē��` I$�(L3���g���uh��N8al7��}O�Gg6�=��k<��|n�4:p��'���d����]��U�&t�-]��dLŢ��k)ζ���Y[��H,�e��	��s�D�sQen*�"VVҜ&��ed[aj�u4����0�3����k�?+�>[G����作����x�O�Y5���7MտC�)4_1�M	���k|�k�k��ut��-�ئ��|�V�E��+�����kM�%�Ԋ/�V�E��+�����b�g%��!��;���C��έ���?'�Z,�/k������4D���-��벶�����3"b�f'T	���$���ē"b	&&& �bF3(�I1)b�&$c0&'O��o��V��뿶^+�?'/�����|�z猲�K-z��@kޝ,t��QE��-m�������1��-u/��V����[�lV�f��M3R�sgȋkh)�x���8�Z�L�n��k�1�M"'��wla���Zm�>/�x�>?����Y���G�� 5�N�>�bR�c��Qþ�s��~�}z��S���  ��	�	f���g���ݷ"ĥ15<oF�/���iϦ�1˺�}x�Vv��QŬ��c1����jF���t��ѫ�ў���׉��m2�s�4]6��¥�;��k<�o�r殛}vײ�c�ޥ�X�;���o;�k���<�����Sl�7�AE���5�o�۵ϯ?�}?��v#��_k0���D��c	��V�P�i�<�k��4�i���k_�~�
��:]���[e�`�%��'ń�c�U�a�b��]�s}7';�R�O������e�Z]�-��V�������J|?S�����_#v:����ӟ�Ϗ$A� ��Z�A\�vc�q�{>��s�0�q�㟢��ts]^�|�O::�[���cF:1N�����t�7m����J�/H$�	 ��ryήn�������_'�^�zY� @$ LN>f���!R9)��F�V�
׺r��ga��t��Ӯ��:n�6�-�P����5ԍ��F���O/��9���h��A  y��O5�˱����M:���0ӟ�O�    D��u��G��`BH$$����H�I	�Bez�x�ږ1��s   �vry��]�7�\���O'�^�zY�    #N%}}7E����vֶ��f�[+3����-YLLc�k�询�c�U�U�TkKJZk��8v��s���   ����~��;�~]�M|~�:c�Ɛ    Yj�
[�m�䥢�m���Xe��0-s�m�8喘�t�%ҙa�;�E��   a[q��y_�������F\^�:c�Ɛ    &&&��ț"p����4ڷV��Imdc0����V��a1U������  0�����s�|a̟F���}O�ۙ��kע8��o���@   (�'l��i(�=��޽,6�b�ק��Z�E���������t�Kji�Lh��Z�1��]Lu���ׯo�iWVgnVɨ  9�)����.�/������skf]zܾ�W��ύ    �5�v"��W�������>��i�v�w����Tڽl6���핕�n�u0ګV�F�Z�:y���o;v0��(���  SMx��;z�Ëm���F�wbܚ��T=��@	    	�׼A�-E�Ka+bp��'Z�٥���j��c�ν�mgZ��&ț�    h�٣;�����Z�ݱ]��3����|=$��@  	 � � I     $H �  
����Qn���z�g������si��^ێ���|y	 �	�7F:�S{+�^�ū��$U5��M������&��v�54�{�~V�Y �[ӭ��Vy�e��x����w=/��i]kש�������p��g���3/�OW��?��>_�O&�_#�r�^�;����RA �5oN�:������Qh�w+�r�8yξ}�Z�GC-4tι��>�>�6�h �OJw9���юq;Y�b��֛4���������+k#�ϱ  9��yΚq}_{�G6�_!�jm}z}4��!� �ь�ն�\�S0�S0�Sz�K$I BH�����H 	 �)���s��G�w�?.��#�A����:���)�)��@@�A %0�A�H I�%0�A� <�o�����Y��g��CC�>���1 !0    %�   $�   $ � VVx��S��s�O&�?%���~��p H �            �$ ������|�o.�;z�]��/o8���~��p � �	           A�"R@�� �'����;�wp��r�g��]��h����8h�9oeg�oL�j��um�v>OJWh����5�]�Z���-^�:s7�^���M�Z�F���p�R�l��t   Q�$�b!��Í�V������򽼻x�����#�}z7Ϸ�p�jq��3�Y9������:����</O4\5���ᵝﭪ��m�:zEs4��-���W�/Lf3��ap  & �'#A&�|]5�Lx���m�z����wr�Ὺ��(
```

======================================================================
## 会话 464
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/deca24dd63f14b88a19cef0dc803c3d120260312.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      ���ICC_PROFILE   �    0  mntrRGB XYZ �        acsp                             ��     �-                                                   	desc   �   $rXYZ     gXYZ  (   bXYZ  <   wtpt  P   rTRC  d   (gTRC  d   (bTRC  d   (cprt  �   <mluc          enUS       s R G BXYZ       o�  8�  �XYZ       b�  ��  �XYZ       $�  �  ��XYZ       ��     �-para        ff  �  Y  �  
[        mluc          enUS        G o o g l e   I n c .   2 0 1 6�� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��               ��              ��    ?*{	�ǡ���V�S�#��1�䁠�XA��ZKy����D^����2�7�T&J�T$s�sSW�A*&�����6*�bG�6�"nx��5DM��@�iEZ�- r�=�wg�����uĊ��]�V��t��Rh�4���"����v�8���1�-�YQd4b��r����bk�:rrK�NM�NEDr�&�sF��C^��p�C1�2��
���f6��zס���K.藹r� |DW��8�1�b��(v�BZj&�i9}*Z]���sgVkĴ��tjMM������V89q#����c��
^DC�Z7'+܉=�x�3_<|����x���{��mt�$��! ��5&!�L>x�5�.�Kv$R�Һ?/�*%��xqzT����^���"����׆+�l��㝨��V�QɇC\�T1�P"I�� �`rF4P���*����j���ܹ����>�z��9�Xh�=N(��������1m�l����Fک�M�;FLN�H<�����@'����6��Ef�t����g�!,r×>�9]#W���i���KYw̶����ua&(;<�� �����Yx;,�t�d��{��ױ����J����3�92�̍Ȅ=�#�T�D�V�QM���xЖ��Ց�����m�zY؞�}4��Ul�<��3��ݴ-�����sJ)#�֠��}r�i��#`+]��ﲶ�k3�����j�7����̊���S�u[>��d�����	�Q�^�c��O�A����2�}��{��4&=妫�[�M\y��\Vџ
6��Ȉ����Ѣ��Ꙑ��d�aK�����3��(թ�r���e�4�+%oq��e�h�K:�L�e:{#F����)9��.SeL�gQ=:ay��w#F֯O!$D�����k�������� �dEj�R��+�6�CKqR1j���,����Z�:i-�q�O��0�YB�97#Q7sx'�p����E���2��ϰ�	�ۜ��gwJUt�q�y��&��etu!��)�]��o4lш;Z�^o%p�;~r!�����e��p4��*�r&A��E]m�ê�Qy`�7G�N��=K�sҞ���oC���Wc\�}kP}Ȁ�ܟr(?C���-�oK��,�8�E�T�>cB�++�I�2��A{�]���̈́���t%�B�ܲן�d�^�w<N�&r�ɰ�N{4B("g��gC��k�����iy;\L��zQ�����[z7��e�/������s��f�NUܜ��P}�%��k����x�DAGZ��435�G�@��=0�܀
[@)%S��X(ȭr��sx-�т�JgYz��I����Ѓa`��a�=8³A�%�7NIݼ�`��67g�����>�g}������K�N����eȜ��(I��땝�A�U�u��@Ԓ�ޗ�c��Z�nK�Ԭ�4�G9�u���3%�r�~X���oA�ܵo?�a���r	�`<7ݎ?*�^�=(� ����.��]VKZ����϶:D^�埤��6�+�!�l�d:����n�Z̎�&�b��s\�n1;�p_E�&��z�O�A^7����)Tc&ڊ��r�p/'�5:1r"^>��m�@�ŪG���׏��}_ѕv�U$�P,h�O�����{.̱tXj;����z94�C�_r��n¾β�W4���@�Xm�SGoC:0�~;����ȇ9�4or9Qy8��DV�܊�NA//���X�@��z@�.��ּ�_i�a�W\�eFg{_SU��WP*�
,Gt�>����a�\�L9Sx����ӥF�����;9�`���E�w#�PZ�gw#�95N@s��i��NGwp;��e�oV,��AL��܈�������]�U�&Y���Gѳ)>�Y��.l�9�P��h*�2�K�XC��H:�����m2���N�y����j�������]}�<-�]8��S*��v@�H۹P;����E�C�xL�q�p�	t=<\+��pu�����O��J��e��(�6QEE�`*����XOf��c0�������|b7��^�32v�N�N�O��9^���k�BP��y��͹�����#��,������6�R	�^��g�?����_���{���K�"���I������щ�i{��(�Ŭ�:�z#��-�0L����'t�*=��I;�����<�Twru�˪�M+*[n�U,��~Z�TgV�Y|��r/&�b�g ���t
���N*2��cSsS�T�B+�
Q�k����x����>E��5�.TG#�{��xyD^C��h}�/�� 1     ! 1"02#3A$4@%56BC��  �:l��lr?���C��z��A�l#�#�~}�8>���C��
```

======================================================================
## 会话 465
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/548b249e9faf4add8d936c963425ca4020260107.jpeg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��              ��              ��    ��Ί¢0�}^Y��^�H�s~���0՝퓚k���ƿ:�]���v]������vݫ�!�Ä\��el^�cV���'�𭷇�0�E��[{b�-
�z�u�C{�&6��aR쟴���h]@=����H]S*.xz�����[l�0Vu�ZkX�b�Uw�H9⭖�΋�a��,��(4�|��%~�������gJ����D�`Y-���Z�ptp��L���]�5�8�si�)K�8�s�K�;�Y���=�<3N�����ғ8�I�M�#���r�i�9�L�p\�qjf:�<�`bmC��m뇜���8���yK����f��k6Y�A�a�D�h=T�]R�(9ͺ�7���� S�L(�T����t�k%�6:��� u7=�7��\�a)vgug�U2����`��V���e�{��4�)cK-��Ʊ �5��X3���q�3,Q1dr����cT���Zr�tj�1���U����[�E΅��I�S�+�f��M��5w(��mD�a
�_ڡ��˘��|*����].��Oֲ$�H��-4��Q#Sx���{�*���{8W��C��+�t�T�՘����G�ۑ��\4I�#N��5O�����C��-��j�0���ʣ��v�����LV�Un��Լ��9;�"�
���-����NQ��?t��_<�Z�Uf�Y�Q����dU����T���Et9����~0�s������=�5���J���i�-s�H�H��t&��'L���t�5�o�B�3����l��ئ�C�ө!2�����0�0}��T�)�[����.nF�j	�E���g�B]��:�C|y6"Ӑ`.Xdշ$��Z��Sv鸧�払慀V���͖�2���y%��q[��ϛo���']��m�0�?E(5%N���?���n� ���Ѯ��)�ɿf'�_�B���e.3!����t����ȃ�m!�	׵�u�HM��3��@���:U^��+lߨ�C9 + �S~i���w����e�u�?�w�j�"��7������!�5�p&��hp_HZ^�@�Y$��Kd8(k�����A��'P�7Q�@���=�4�_w:�0�gV�K�F�>Y�KL���F��|ۮN��r�*slPg��a��R��:�w��t�T�������q'mF����$�L���#۞s��>�3!]_���_N��[T
�K�^�>��ϕ�
-.hR���똧�f��:!}|�\�I�^W�ִDӻ��R��tpeǆp��X�]�!G=L�B�����nϷ��]����i����>�v� *u�n��p�ֹ�%�e��L͍������$�ͳ��UQ���OA�z5�<�yP�F^��t2���u7���m9R��x�pO+֕��>F����'����F�����l7�~<�&�b�,>�V����������ὼn�����>G5A����۬6�6�7J��m�ϔR/3�&�3���P�v�+m��I�g:�]?n��6Br RB(���F����;� a���vKLJv˽w�e�6��2�e�0���&��γa�S�� ���U�c6�+���D�*�r����B"��Rf�v��iq7�j��t�+Y��o�`��K�����,�*#|�O�c�n��p�B>kq��T���I�<��j�.�� =���f���� ��VXB<�����Q�5�:��Y�~aG�2&��[j�� >������Ni��2H=5
.�_m9�_��K,0�E���.&�1gΐ��R�H�!�����1�p/)7��ή1�.��f��l�Ԯy����>$1X�U���Bh�������D-�m�ުM�N�K�S*Ӎ�%�%�OD�����
d����tB���D��Z�(�Yë����UG����VELQ�h����[ڡ�-�A�y֜��/^)��ؿU���d�n!w�U��9�6�����@�էa>S�qf�K)�K�JX]
�|�������E���˚/,6�z鮬sAqe�3E�DF��-Ԟ�EҪi$���9]��.N�U�:N�Oj�ز4��T�lve���9n�`���2`���R/sE{^���Y�M&�p��|5��dZ�F���uұYѴ״j�d�R�Տ?0��Λ��e�� J�6����3��}@C_^Hξ��p�P.�XU�!\���,�����B4�m�'H���c�}�Vƣ��iC�+HW�O��,���P'�����_�}|*��?�$�`��$J��k��������h�<}���mc�l���]�u=�GB7Dj�g�{�خ�i���Y���w�~"��X7�5�UQt�Y�y��J�nX7F�����&;�|q���U�$0��S�Ə��`���8`�Y�a�wj;8�eVL�{ov�]���dt}��w�s����|w=�m���Kj�g6��p��:ƪ˦�qYװ�/�Q|�^�톅�r'��<�� .     !"1#2 3$AC04@B��  а<�~:���k��� ���*/S�MiDV��ʬ��磩�M|��LEש��[��֦[I�aT�Hu?�6l4~���'��`�2��D}2۹e������׭��l������Ny�v^���?Ih�Z`2\�@�&f�|~�UM��굪1�l
=6��2�l8K�5X'ק5Q�z�ڳ+�_a�T�><�NDV�MF���U�ǌF�AoP� ��NƷ*�0]|TC+.�w779]l�<��xΪ�������V�ѯ����[�0���� UI�9"CЏ95���P�d����|��\0ls�c}�:��,�b��Y�;��8�����8����uyXL��Jq%�-}����Dfc�Ԭ�j%����\ž�9_TF�C��c^/�l��
```

======================================================================
## 会话 466
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/dad9911d7c9843818e8363b082aca0dc20250919.jpg?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 

 ("&#0$&*+-.-"251,5(,-,�� C	,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,�� ��" ��               ��            ��    �*���aԄ�@��!)�m<�)`#ƫM1z�+h@�P��&R"�b.�ֶ�L���v2�bR��"�#$jz5n�M�2�jDZL䑝=S�!+'I�^�)��:N�1�$/ѵ)ԑN�Z��/ň��؊S�1�!4�W�V�I��#3�VKh3��� �`a&�i����m5h�0���3;"t��'�Q�/G$�d���&x�,
4 e��N^��Z�a"�7V0	@���Q�lW�Jo)f��DD"�Z+J0�J8N6D�:[�	,��@�NF$�E�ç�� �IEK�X������u4��(�I����j <rT�I%n����TaY�*�(�@����Qs����q��ߡSG�nd��� ���� ���ƓMn'�N3V��'HhN�4&"��AQ��ٷ�r\��p��;�ԋ	�u 5���٩@;)��b�\-�6���≏��\�A�ßQ^��n�EֹKXb��KM��|�m
>�Z	X���Kn�[pY4��pWL��$AӬBq��׀)%�l��g-�K�����J�婄�er�X�Y�⻌l^'C6�Xj�FW�]З=K[�ޱ���TÖ��5��d��4��M��GE����S��8�O�0�zrv�%6�ز#�ݜ�$5vd�L�Τ��g��妬���l�W7��3��p��W�����9��q��H~�b���V�(w���!��,͍%0�'���@ֳn�ѷ'.۝�4����qdf�x$�4��Հ�$�TA�:qM�FN�2�j�p�)#�.w#���%����֗���Q���O�>o
��My�5hv��	���u�����QBhG�|Pi1wcgi^�-��2��963v+�|U�,������ֳӝ��A�Z��q�a�N2vҧ�W��2] ��x�wM;�\Ғ��gW�*{q�;b�:J��0:f� mBie������zA[MMQ-�(bj�ٗ,���j�X����f�z|{+���-����(�Lӧ@�H�t�FQ�#
aZ�f�(���[|�fhi{6Unx��,�^���SG�j�DfԚ��ebvֽӷ.ÔK��� ��1�J3>���EPT���ֱ+M��ߐ+��Fb���T��X]&on#�_���uv!	�d����L��b�U�2�A�����3͝��sW��8�^�l`N�S�P��Pfeܷ����ߟP���cV��%bj;�[�2��F�_���l��IG���s�����Եe�˱%
���
Q�nҍB3�3I����V�R�%	f���S�;�>O�Ӝ&>_<ۮ"�� �c�̣���8$��r���!=n]뢬uh��� �ϰeb��-���Й�V�T�.���أ�˳jP�3��n�-~�2�	�&vH�Q;��%X�*�ÔI��p7-�R1��%-���F��"�I���K���%�,�;��C�L@�돢��`P0u�x6��PF�m�ԡ{�I�7zp��KQ�ʴ�>�yE�ó�p ������E�	!����?��4����G��X�E���^�� ��˝'օx�T)B�NC��΍���!,�#|��H&�������nct��ڗl���s��J�8�BqX��vtf��TE�M�IR��� ����A���l���hq���@�ɼ�v�BЌF� �s�B���D�2�`�EKU���#GBD�f(��:�a����)����v���]9�R�Jm2-6����$B$�6*hSH�f��g��9,ٚ�etZ+�SF�Jp�"	��vCilD���3c�s�b��/5��Vos�F���Nk�繪��a���OJ����L���٩sZȏ��bBTI�c4��Q�f��P�	���X�1"#���SW��"�<c����b��n�d�v�2���9�i^��<㿖�=��:Q�����z�]{�`�ݸW�jɯ��{�N�V4<�9�{=2�����X�E��+ �͝^AB%�N-x(�@��Ĥ����~�w7o&�_��~��1�Z�id�K ҹ�����'OAcu�:*���c�\y�)�wÆ��L�(Ki��
�:�sj�yz��{�~���FkֵI���Z�O�|�9��%ۈ�H�#�#Q��DfLJQ�4�ũf���%��h@L�4Ț)m�=.h�͸z!	�#��@6Љ8o���R���hd�8ӌ���R4{��|�'���Ǯܣ?W'������*��ԝʅ�iWСӐ�8�#��� �Gi$�2i��\�U(H,D�d�!8�T�5:��>�W>u�5�nJ��PkVDe��.����<�q[�N��R����M<��mW�{��Kh�.�2�.]$35ScQ�tio�#8��&X��@E� �xD&�t��DE�2EZ�f�J$�X���Ԯ��O��
] E{i+[{p>��vI�q�ɟ�ø�BQ�����t�2��`3�j�̐��l��˪>� xo#(���!�(�h������y�b��~{���mn����&�4ƌ·���ל�{&쵗fl�P�C���˘�����%�b,+��R���é7џ�$n��t����lq�=͢�X�������-��Y&��5�3�3Ii�1X&+,���Y�5�q��1���:[+r��c�����nݠ�a�o7�N��E:���Է�f�_�瑳s���ާ/4��өr������p�-����	��I��3��(�E��'�B�ɕ((���ͣ(�$vv�	�E��d��J���)@��ƶ*b�7oK���ǅ�;���7^�AY��ѫж9^���g�K��bgBt�y`҅2J�HS��y�r�3yi�[xz�γ��F� ���1,�o���0L��T���g���/��=�?[x��a���}>�Z�^����<���O7&u��<7]ӕ���Y0J:MRL��0�v��2M3�f�4�<��4�\�e8�Zc�A��y�$�"��7d��Q�Ҥ��������l�ڨ�Mf��f�[+k�Fw]0
```

======================================================================
## 会话 467
**请求**:
```
GET https://prod-alicdn-community.kurobbs.com/forum/3a9599d912734731963ad3c194f53fa520250827.png?x-oss-process=image/resize,w_500,h_16000/quality,Q_80/interlace,1/format,jpg HTTP/1.1
User-Agent: Dalvik/2.1.0 (Linux; U; Android 15; V**A Build/5c74ecb.0)
Host: prod-alicdn-community.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
```
**响应** `HTTP/1.1 200 OK`:
```json
���� JFIF      �� C 


		
%# , #&')*)-0-(0%()(�� C



(((((((((((((((((((((((((((((((((((((((((((((((((((�� �" ��             ��            ��    �к_��B����g���F[4$�I���ެ� Ụ�Ż�U�goZʞC�S9G�sg�|���h��Ng�aE��4} �p��\�>C��o�¾e/O�gU	i
�Z���Q�׷?ݘ �8�9�QD�Y���Z5S;���N�la���g���ϯL�B*��m������9����6<v��z��Vn���>��k�u�ܫ�5�*ƹ`�Nc�n0���t��u<;)�Ԑo���^YH��Il�Ժ@g�󔥵0��a$��A#����v~�\��֐�\��t�:�U�A~ŭ\�kY�mN�^s<�"��}�u|���v8�S����~U�ƨp�*��zBei�c�(jZ&�y�VO�k%b��j�Ѕ)�<2�
�:5�7SL�ÕΧ�����*�2:1��[�G��iQ)������D*Uq�擣�0.��Ϥ}4��Ux�R̙�y���.
����ns�߰L��@{��O��a�)`M���I�\�/mbu�Ɗ<�>�Wb(�1��ꋹ��W'��>�t�u��9E��pC�b7�ۗ�ӧ+/�����_Y�oaRieS�R]��rk�g��tHyT�������
��"Uo}�|ia�맇F�br����@���U��x]�H�ŧ?���[�N�:�x��$�p�������d �{B�ʽ�{�������r�t�MC���QO1	tDyU��C��>���d����-��=�J^�*A��:
����5�$���9����>Fc�o)�����Bv5�q��&b�s���'���0��� mmZ��ך���)Y������ٙ�,�I����,��~�J�9�V�P�~�����5�;�Gg�V�ś52f�e�e���Q�	C�j��F�mѧ����iD��wk��R����])TMV�]�y��^u�z8>���c� ,O�\�x�r2sמ��5MwA��f�,�Z��Ӯ�5}!MK`�I�&_��Pr�6�K�+���y�'9�T�)����<�҉��.�&o�X�˹.$QCC"3�HD}�NS3g�TH@ٺ==gA��,&G��㕭������1�%p[���I������n�!�l9�T;��Z�f A�A�X�֮_���L���ˮ���p"Z*[ $��̝�/{\։My�!u,Y��j����	��_���ME�\�W��e��%�C�`��V#L�8��lY��s�5j��(�0+_ʸ�4Mr���+9E���-�<Y��x�"e�n��ǡAszךb]!T�ND��*��g�����Yt��^��P�I�W�n��뙪ݞJnKL�rp���@��Vc�᥾2�\Yꏝ��ݬS;s\VG4���타b��x�%~k�zz;D��}Z(�_��4sU����~u�ߞ��.��q;�v}u;+6�Q�i'v��,Q����7'�,�Q�;��s62K�7g�5����C}���h�vs��INӒ� $��_>�yW�A�Vr�n�}�g\3�g_��ٙ䣯����j��v�8kc�w��6���l��{G7i����逪Y�ы��,y�)�I�[8!J9����_.�N2�`���f��{hDj�V@ȫT�^�ݍ�1#eo�����ϲ�p���#~�~��Ss��,1�T>u��η&ͺ�b'�*U*�S��B�+��Oܠ>^n�1s��������
ۭ�5zO$�V��y����B�>�ј,r����'	�<�7R��g�-���1��^��*A�>%,�egO�
}3�Ko4X�iFw�_Q%���;�P�ӓ�A�_*Y�s�f��6x��j�O	�%��v���'�ڃ�=�ǂ{D�����s�=���#��I�k���W��F��C�d��Yλ���<���羧�篇�/]dlfy˺hgƪ_*��7�����t^�c���ʹ���k�5~Z����Y^��^�g���՘Kc�T�-uq�:���^��.�q���GK��&��^�Uy�Jޓ��O��NS�?/�r�����᧩ �V�����`�oO��7�� +       ! "12A03#B$CD��  ���[k+T3���W1�cڤ,q�����؄b��c��Qc�	��x��I&K��ap��/��#��f�y�!�cьdcg�ω�6�q�w�Q*(�#��8�钖x��e���OdH�/#��m�2��aۻ�Tb萺x���Kɋ�G��>Jb໖OnFyn��=ZۄV�if�6E��62υ2]4���F���]<k|QϏ$%�cB0qh���h��҉�hǖx�TM�p�y"�y#'��{L�g���*�+D"���F�1�\�4b��,���������vὩ?�-�"�8ӃCB�S[c	���Z!%�3R�G�q#�L��7��ȟ�ҥ?lq�1�J��j����� ;����Csq�dC6X�C|����e�v/�,���uKq<\�<%�5��Q���!��QB+�SR#?�&��WĽiZ�_R��hhd�#�����B�*C�7w�(N�o�@����'��-b��Q��q�)�bDQUg��	
�����3��D�����.�X�=/�z��ȣ	M�B�.4}����_W�8��2�w�v�t��H\�M��zD�-_�^d=Y]�Z^�kF96<U�՘q<��ۄimc���Y�BW�[wGYs��exȨ���+78� �ZV(��$��+�n�pq��Z(�FV���(�,���\�Ġd�/)e�����u�/��K}���?)�1��5(|�A�8f�$4V���eK$6Y�k��E[+����>Ӥ�BR�O�=k�h���8��N��p�y���� ��Ro��6.5��u�:mi\>"X���&ҹhc����q����(��3���nQ]��'�9x׋�#/�mco|r8�d��xj��v�FC|�^�ZWk�i>!>
```

======================================================================
## 会话 468
**请求**:
```
GET https://api.kurobbs.com/config/version/queryVersion HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=0b5ad6e5-d849-478c-8f9d-b8168f7de352e3f89e05527a9540bfa7752ea53fc910
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "backupDownloadUrl": "https://prod-volcdn-community.kurobbs.com/apk/93a5b9b3bd3445dd94c27b6894a22ccf20261203.apk?auth_key=1797394913-c41f20e2ffc4419f96a66ece8401796b-0-3ee8ed72b5ff6dfa0dbae066d4c1704b",
    "downloadUrl": "https://prod-alicdn-community.kurobbs.com/apk/93a5b9b3bd3445dd94c27b6894a22ccf20261203.apk?auth_key=1797394913-99bdaac63b2544de86b17a86b931c99f-0-acffee52b6b234ec43894712b4159a0e",
    "forceType": 2,
    "hasNewerVersion": false,
    "md5": "",
    "versionDesc": "1.新增游戏版区\n2.修复了一些已知问题",
    "versionNum": "4.0.0"
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "93f96765-8885-4f5e-ba8b-3a89b8e2cd54"
}
```

======================================================================
## 会话 513
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: C1 3F 9A 2B 36 5A C1 FF E5 53 72 FD 5F 2C 3B 0F E2 DA 53 A2 77 02 3A 91 28 53 96 3E 52 73 E3 3C
"Time": 1993/3/8 2:32:33
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 514
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 9D 7C F1 E5 46 5E 1A FC 25 ED 6C A2 58 3E 4D 83 62 F7 09 59 46 18 10 85 D2 E8 DE 1F 09 59 C8 CB
"Time": 2092/3/31 21:29:01
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 515
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 7C CB 6F F1 8A CC F5 DD 91 57 27 44 29 DE 43 D8 E1 5A D2 1C 9A 7C 6A 0F 79 71 0C 90 B5 5A BB 1E
"Time": 2098/5/11 16:34:04
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 516
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 37 C0 6F E9 5E 41 3D A5 06 3B 94 64 DD 09 3A E2 F5 7B D4 CA C8 8C FB 73 03 E1 56 81 0C F2 80 2F
"Time": 2094/2/8 5:03:51
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 517
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 2C 06 70 7A 72 48 49 B4 1A 6A 19 2C CA 70 C4 52 A7 A5 98 7F AC 9D FC E3 68 1E 71 1F 7F 24 E9 FF
"Time": 2035/2/4 8:32:44
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 518
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: D2 CE 23 49 6B DF BD 31 AF 1A 79 C0 E2 C8 99 98 92 A4 0D AE F8 13 83 CA F5 04 A7 AC 63 8A FF 3A
"Time": 2008/11/19 16:31:14
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA25
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 519
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: A8 B3 42 0B 64 41 15 DA AA 16 E3 6E EB 2C 0B 84 CF D1 60 FC 6E 14 A0 92 DC 6B 4A E0 B7 A8 46 64
"Time": 1975/12/27 21:59:04
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA25
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 520
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: BD 32 22 65 AC 02 0A D5 7E B8 88 BB AF 57 57 C5 91 BA CA A0 4B 15 9C 8B 16 67 EB 87 5A 07 6F C3
"Time": 2023/10/8 12:40:29
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 521
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 7C 00 79 6E 73 E6 F8 3C D3 A2 C5 2B ED 09 C8 8B 95 6C A8 71 C1 88 AD 17 6B 1A 35 04 FD 3E FE DB
"Time": 2028/9/24 23:55:40
SessionID: 29 35 00 00 99 7F 30 BB 99 5E 52 70 AC 70 BB 4C 39 84 0E DD D2 53 32 DD 15 D1 04 36 74 56 3C DC
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 522
**请求**:
```
POST https://api.kurobbs.com/config/getGameWiki HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "gameWikiVoMap": {
      "2": [
        {
          "appForce": true,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650722998491850.png",
          "id": 15,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/events2.0/index.html#/zs-month-sign/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650726487529121.png",
          "wikiName": "每日补给",
          "wikiType": 2
        },
        {
          "appForce": true,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650734258953509.png",
          "id": 35,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/pns-box/index.html#/pns-role-box",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650736533125915.png",
          "wikiName": "作战数据",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650748049765287.png",
          "id": 48,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://wiki.kurobbs.com/pns/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650750307610677.png",
          "wikiName": "WIKI",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650756386775471.png",
          "id": 73,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://web-static.kurobbs.com/pns-tool-team-reco/index.html#/home",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650758765290547.png",
          "wikiName": "编队推荐",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650764715392799.png",
          "id": 72,
          "isNeedToken": 1,
          "isTask": 0,
          "showRedPoint": false,
          "showRepeat": false,
          "url": "https://wiki.kurobbs.com/pns/item/1327338440091525120",
          "webIconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/1787650766928563715.png",
          "wikiName": "萌新入门",
          "wikiType": 2
        },
        {
          "appForce": false,
          "customSchemeUrl": "",
          "iconUrl": "https://prod-alicdn-community.kurobbs.com/postBanner/17876507722358
```

======================================================================
## 会话 523
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 524
**请求**:
```
POST https://api.kurobbs.com/config/index/windows HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [],
  "msg": "请求成功",
  "success": true,
  "traceId": "abf80182-6f7b-4078-bdcc-d218a0e08fd4"
}
```

======================================================================
## 会话 525
**请求**:
```
GET https://api.kurobbs.com/config/getStartupConfig HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "gameIndexBg": [],
    "icon": {
      "id": "0",
      "url": ""
    },
    "startup": {
      "id": "0",
      "url": ""
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "26725352-3aa7-48dd-ae70-3dd4bbbb6c14"
}
```

======================================================================
## 会话 526
**请求**:
```
POST https://api.kurobbs.com/config/getAppConfig HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "addressUrl": "https://web-static.kurobbs.com/address-sdk/index.html",
    "eventCalendarUrl": "https://web-static.kurobbs.com/mccalendar/index.html",
    "game3RoleBoxUrl": "https://web-static.kurobbs.com/mcbox/index.html#/mc-role-box",
    "gameConfigList": [
      {
        "gameAllForumList": [
          {
            "forumDataType": 2,
            "id": 2,
            "name": "推荐"
          },
          {
            "forumDataType": 4,
            "id": 18,
            "name": "官方资讯"
          },
          {
            "forumDataType": 3,
            "id": 3,
            "name": "伊甸闲庭"
          },
          {
            "forumDataType": 3,
            "id": 4,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 5,
            "name": "同人图"
          },
          {
            "forumDataType": 3,
            "id": 16,
            "name": "同人文"
          }
        ],
        "gameForumList": [
          {
            "forumDataType": 3,
            "id": 3,
            "name": "伊甸闲庭"
          },
          {
            "forumDataType": 3,
            "id": 4,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 5,
            "name": "同人图"
          },
          {
            "forumDataType": 3,
            "id": 16,
            "name": "同人文"
          }
        ],
        "gameId": 2,
        "gameName": "战双帕弥什",
        "iconUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Haru.png",
        "productId": "G148"
      },
      {
        "gameAllForumList": [
          {
            "forumDataType": 2,
            "id": 9,
            "name": "推荐"
          },
          {
            "forumDataType": 4,
            "id": 19,
            "name": "官方资讯"
          },
          {
            "forumDataType": 3,
            "id": 10,
            "name": "今州茶馆"
          },
          {
            "forumDataType": 3,
            "id": 12,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 15,
            "name": "新手"
          },
          {
            "forumDataType": 3,
            "id": 11,
            "name": "同人"
          },
          {
            "forumDataType": 3,
            "id": 17,
            "name": "Cosplay"
          }
        ],
        "gameForumList": [
          {
            "forumDataType": 3,
            "id": 10,
            "name": "今州茶馆"
          },
          {
            "forumDataType": 3,
            "id": 12,
            "name": "攻略"
          },
          {
            "forumDataType": 3,
            "id": 15,
            "name": "新手"
          },
          {
            "forumDataType": 3,
            "id": 11,
            "name": "同人"
          },
          {
            "forumDataType": 3,
            "id": 17,
            "name": "Cosplay"
          }
        ],
        "gameId": 3,
        "gameName": "鸣潮",
        "ico
```

======================================================================
## 会话 527
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398205508",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "f3ab7ba8-f678-4142-b0f8-a95d733a0b46"
}
```

======================================================================
## 会话 528
**请求**:
```
GET https://api.kurobbs.com/forum/app/topic/hotlist?type=2&pageIndex=1&pageSize=20&gameId=3 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": [
    {
      "browseCnt": "428958",
      "discussCnt": "17539",
      "remark": "《鸣潮》4.0版本「归于暮乡的旧痂」，12月22日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1796201228499722018.jpg",
      "topicId": "452",
      "topicName": "归于暮乡的旧痂"
    },
    {
      "browseCnt": "192603",
      "discussCnt": "3587",
      "remark": "水牛岩的猫耳淘金客，正在努力成为让大家信任的首领。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973730098310924.jpg",
      "topicId": "446",
      "topicName": "露希尔"
    },
    {
      "browseCnt": "292648",
      "discussCnt": "3885",
      "remark": "旧伊甸的老板，行于黑与白之间的灰色之人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973676182217868.jpg",
      "topicId": "445",
      "topicName": "安娜"
    },
    {
      "browseCnt": "1301043",
      "discussCnt": "32667",
      "remark": "《鸣潮：永明的烬焰》年度篇章12月22日即将开启，敬请期待！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794973501652999132.jpg",
      "topicId": "444",
      "topicName": "《鸣潮：永明的烬焰》"
    },
    {
      "browseCnt": "123839",
      "discussCnt": "1520",
      "remark": "欢迎漂泊者参与莉莉表情包征集活动~成功参与活动投稿就有机会获得星声及周边好礼！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794381554998948999.jpg",
      "topicId": "443",
      "topicName": "莉莉表情包"
    },
    {
      "browseCnt": "1423452",
      "discussCnt": "29401",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378493109943740.jpg",
      "topicId": "442",
      "topicName": "3.8版本万象"
    },
    {
      "browseCnt": "1182617",
      "discussCnt": "11107",
      "remark": "参与《鸣潮》3.8版本创作激励计划即有机会获得实物及星声奖励！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794378417120457225.jpg",
      "topicId": "441",
      "topicName": "3.8版本攻略"
    },
    {
      "browseCnt": "3069664",
      "discussCnt": "36579",
      "remark": "《鸣潮》3.8版本「旧梦凋零的百合」，11月12日正式开启！",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1793343445021143810.png",
      "topicId": "440",
      "topicName": "旧梦凋零的百合"
    },
    {
      "browseCnt": "2552909",
      "discussCnt": "23781",
      "remark": "被卷进联邦城共鸣者战争的调香师少女，因特殊的共鸣能力，在战争中成为了一名心理疗愈师。温柔的少女无法阻止战争，唯一能做的便是拼尽全力拯救眼前的每一个人。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1794195518041381211.png",
      "topicId": "435",
      "topicName": "莉莉"
    },
    {
      "browseCnt": "504613",
      "discussCnt": "5928",
      "remark": "《鸣潮》主题剧集「向彼方行」正式启动，敬请期待。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1784267258981523471.png",
      "topicId": "407",
      "topicName": "库洛映迹"
    },
    {
      "browseCnt": "486143",
      "discussCnt": "12034",
      "remark": "美好时光在此驻足，一杯咖啡，一路有你。",
      "topicIcon": "https://prod-alicdn-community.kurobbs.com/postBanner/1777260684569706995.png",
      "topicId": "3
```

======================================================================
## 会话 529
**请求**:
```
GET https://api.kurobbs.com/config/domain/whiteListV2 HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "domainList": [
      "punishing7th.zspms-game.com",
      "bnb.kurogames.com",
      "kuromc4p0event2610.test.modiarts.com",
      "10.100.80.2",
      "newfederation.kurogames-global.com",
      "kuromc3p8imsteamgalgame2609.test.modiarts.com",
      "diersuola.kurogames-global.com",
      "punishinghomeward.zspms-game.com",
      "mc2-act.kurogames-global.com",
      "mc1-act.kurogames-global.com",
      "jianxian.kurogames-global.com",
      "b23.tv",
      "web-static.kurobbs.com",
      "music-h5.zspms-game.com",
      "pgrconcert.kurogames-global.com",
      "https://detail.damai.cn/item.htm?id=1058699220098",
      "act.qzone.qq.com",
      "pay.kurogames.com",
      "2ndanniversary.kurogames-global.com",
      "wuwa-act.kurogames-global.com",
      "fxxrgyh.kurogames-global.com",
      "wmtwdxk.kurogames-global.com",
      "mc-act.kurogames-global.com",
      "scsa.kurogames-global.com",
      "punishing6th.zspms-game.com",
      "www.bilibili.com",
      "zhlnxt.kurogames-global.com",
      "ynyx.kurogames-global.com",
      "pnsreflections.kurogames-global.com",
      "www.nvidia.cn",
      "punishing-xlhj.zspms-game.com",
      "mcseptimont.kurogames-global.com",
      "mc.kurogames.com/echoesofreciprocaltides",
      "zanixiaban.kurogames-global.com",
      "mc-carnival.kurogames-global.com",
      "live.bilibili.com",
      "pan.baidu.com",
      "poisonmc.kurogames-global.com",
      "shop.m.taobao.com",
      "kurogames.tmall.com",
      "mc-echoes.kurogames-global.com",
      "punishing5th.zspms-game.com",
      "kurobbs.com",
      "pulaodessert.zspms-game.com",
      "wiki.kurobbs.com",
      "incomingcall.zspms-game.com",
      "webevent-ehcoes-mc.kurogames-global.com",
      "mc.kurogames.com",
      "webevent-zhounianqiandao.kurobbs.com",
      "webevent-zhounianshuju.kurobbs.com",
      "webevent-tea-mc.kurobbs.com",
      "lunaffl.kurogame.com",
      "mc.kurogame.com",
      "survey.kurogame.com",
      "www.kurobbs.com",
      "www.wjx.top",
      "pro-cdn-sdk.kurogame.com",
      "bilibili.com"
    ],
    "jsWhiteList": [
      "poisonmc.kurogames-global.com",
      "pgrconcert.kurogames-global.com",
      "incomingcall.zspms-game.com",
      "kuromc3p8imsteamgalgame2609.test.modiarts.com",
      "www.bilibili.com",
      "webevent-zhounianqiandao.kurobbs.com",
      "music-h5.zspms-game.com",
      "webevent-ehcoes-mc.kurogames-global.com",
      "fxxrgyh.kurogames-global.com",
      "jianxian.kurogames-global.com",
      "live.bilibili.com",
      "zanixiaban.kurogames-global.com",
      "wuwa-act.kurogames-global.com",
      "pnsreflections.kurogames-global.com",
      "webevent-tea-mc.kurobbs.com",
      "www.kurobbs.com",
      "mc.kurogames.com/echoesofreciprocaltides",
      "mc-carnival.kurogames-global.com",
      "pan.baidu.com",
      "kuromc4p0event2610.test.modiarts.com",
      "mc-act.kurogames-global.com",
      "act.qzone.qq.com",
      "pay.kurogames.com",
      "scsa.kur
```

======================================================================
## 会话 530
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398205528",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "966c34c2-42a7-41aa-abf1-ed336d67f44b"
}
```

======================================================================
## 会话 531
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398213200",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "453a5c52-11a7-4f6d-a380-d68f9c476d8f"
}
```

======================================================================
## 会话 532
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 533
**请求**:
```
POST https://api.kurobbs.com/user/getSmsCode HTTP/1.1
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
Content-Length: 31
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

mobile=<REDACTED_PHONE>&geeTestData=
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "887d6590-ff5a-4f03-bf08-7bb902d2eaf7"
}
```

======================================================================
## 会话 548
**请求**:
```
POST https://api.kurobbs.com/user/getSmsCode HTTP/1.1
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
Content-Length: 826
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

mobile=<REDACTED_PHONE>&geeTestData=%7B%22captcha_id%22%3A%223f7e2d848ce0cb7e7d019d621e556ce2%22%2C%22lot_number%22%3A%22c877e82b76424151bc0d79967c4197f0%22%2C%22pass_token%22%3A%22dfbc01f07da412601af430403cb266f06122f08f851b917e7b0c9eb99eebc98d%22%2C%22gen_time%22%3A%221797398222%22%2C%22captcha_output%22%3A%22OWMb_b69WOvFjOOf_XDH03sRUTizBW_zGM5UOIHL2BZLjvpnu-xHWi_r2FL1Cs1JWApWYomzhCoX7yBN_mU4E0Y0ryfq8UJVRW3BF-s-l3ziZvMNHA_TdFoPn2_Vmgm8CKrh02xo-eTvHp97lB_xJzisRjADKKLHOZgwAOj_oGSb0z0FvWUnsB2gLFFf1yGqzcKFM_HCAgtN6IkXCz_JCQohI1SgleyvkugOULJ9b99J9mx5eCVb2m_PkouCvzoNbeEQ-Z1fI79OuFXdV3pribTZTDQpsodM_PvB5gQTkuv7SIgqAzPefslp3NvP9AxDcFQDxTm6hdiFSHZrnLEHDFjIGtae5UqC4Afw9ua-xrFoWTFZjeektgz9RN8oskcQfDfSkmXY-Y0ziC5Xqzf5BcUXiUy1TleMCKyGFsvK6B9X3pTmCfvVwBDqmDi4z4MbxAmlqBkcJOozgw_QeZqW30f7WLZ5J6EGBg4J5C3CyLe3WL8HdLr4wmTmnm3v6eGc%22%7D
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "0ae7dc86-d807-42d9-9239-ab22fbf95bb1"
}
```

======================================================================
## 会话 549
**请求**:
```
POST https://api.kurobbs.com/user/getSmsCode HTTP/1.1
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
Content-Length: 31
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

mobile=<REDACTED_PHONE>&geeTestData=
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "b7e6d342-561a-4769-9481-e6c8e90d2340"
}
```

======================================================================
## 会话 560
**请求**:
```
POST https://api.kurobbs.com/user/getSmsCode HTTP/1.1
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
Content-Length: 826
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

mobile=<REDACTED_PHONE>&geeTestData=%7B%22captcha_id%22%3A%223f7e2d848ce0cb7e7d019d621e556ce2%22%2C%22lot_number%22%3A%2231a1ce7d977647ddb9337599e213ee2d%22%2C%22pass_token%22%3A%229a0e721df9b137210e5b651e3bdcd3d62055a43dd44c51112c21520c68b96660%22%2C%22gen_time%22%3A%221797398338%22%2C%22captcha_output%22%3A%22OWMb_b69WOvFjOOf_XDH03sRUTizBW_zGM5UOIHL2BZLjvpnu-xHWi_r2FL1Cs1J09mNn2FTJPe6-D6kaDxe302PJlsIuDe4fVOtboogLLZ5Xnjbc2PIaim8BoLT9RWCx86UfSqlPBd9R7WiI1Ho8yejjVNoP_Ce2CeF2UxA0N6MmtwdnIUKtjkqdC0tCa-QP5lxaDTQnbCZtHBEBCcHm3nrxVGdkQKQXRrtsGgpd4gKaOfweQ4f53G54SiZWWwX3xqJpLSxUhUK71hMIZ5cy2PKp5Ax0EDYRO9DI9xh6XUh_dUkjUNEth37i--8MCXwmwqjNrM3CrIufj0f9-y_Y5WL4mJbi_x5qorXfvpmouKGOGXj-T2tMay65ox7jqB38tdCbYN8gy7wNY0ehG0vbEZ4nNTysEA2M1h2ueJxnQvr6QbCOwg2JpBEUqXsOxjzux5wKPbd-bfezict80WpDySF2yWIB09DUa_EdHvhyJTCrJFkHWHPeOCO2-Z86OPi%22%7D
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "geeTest": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "67640341-e3a1-4b27-859b-25c82ad1944e"
}
```

======================================================================
## 会话 562
**请求**:
```
POST https://api.kurobbs.com/user/sdkLogin HTTP/1.1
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
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

code=123908&devCode=79075B2FABC11514D9388E3D2C1928B791D628CA&gameList=&mobile=<REDACTED_PHONE>
```
**响应** `HTTP/1.1 200 OK`:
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
  "traceId": "a95cf4a4-893b-4c14-8158-87eb104344c7"
}
```

======================================================================
## 会话 563
**请求**:
```
POST https://api.kurobbs.com/user/block/list HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "imBlockList": [],
    "blockList": []
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "582765a6-80d3-47d7-a5ec-49d1473de681"
}
```

======================================================================
## 会话 564
**请求**:
```
POST https://api.kurobbs.com/user/push/getSwitchStatus HTTP/1.1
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
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "activity": 1,
    "assistant": 1,
    "chat": 1,
    "comment": 1,
    "dialogMsg": 1,
    "follow": 1,
    "like": 1,
    "tool": 1
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "eaa573e1-8351-4951-b53c-c54eb20d780f"
}
```

======================================================================
## 会话 565
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 566
**请求**:
```
POST https://api.kurobbs.com/forum/list HTTP/1.1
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
Content-Length: 94
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

forumId=9&gameId=3&pageIndex=1&pageSize=20&searchType=3&timeType=0&topicId=0&needToolCard=true
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "group": "recommend_b01b",
    "hasNext": 1,
    "hotTopics": [],
    "postList": [
      {
        "browseCount": "30295",
        "commentCount": 136,
        "coverImages": [
          {
            "imgHeight": 1080,
            "imgWidth": 1920,
            "index": 0,
            "pointOffsetX": 0,
            "pointOffsetY": 0,
            "sourceUrl": "https://prod-alicdn-community.kurobbs.com/forum/1889d3de7c5a45f6b232ed7c8903eeb420261214.png",
            "url": "https://prod-alicdn-community.kurobbs.com/forum/bfd308b5a57b4e688d0958b8596abae520261214.png"
          }
        ],
        "createTimestamp": "1797216062000",
        "gameForumId": 10,
        "gameId": 3,
        "gameName": "鸣潮",
        "identifyClassify": 1,
        "identifyNames": "《鸣潮》官方",
        "imgContent": [
          {
            "imgHeight": 1080,
            "imgWidth": 1920,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/1889d3de7c5a45f6b232ed7c8903eeb420261214.png"
          },
          {
            "imgHeight": 1920,
            "imgWidth": 1080,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/a6884451825d4a5a9d39d49168447d4020261214.png"
          },
          {
            "imgHeight": 888,
            "imgWidth": 500,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/6238bec3fab94c3c82412453e941594d20261214.gif"
          },
          {
            "imgHeight": 888,
            "imgWidth": 500,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/6bd754df7b5d44b0921dac8dddf16b0320261214.gif"
          },
          {
            "imgHeight": 1920,
            "imgWidth": 1080,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/e4f55cdc69a14e90a767dc75debd567e20261214.png"
          },
          {
            "imgHeight": 892,
            "imgWidth": 600,
            "url": "https://prod-alicdn-community.kurobbs.com/forum/3bd3be27f6b741dfa7876cf2d002bab920261214.gif"
          }
        ],
        "imgCount": 6,
        "ipRegion": "地点未知",
        "isFollow": 1,
        "isLike": 0,
        "isLock": 0,
        "isPublisher": 0,
        "lastEditIpRegion": "地点未知",
        "likeCount": 3725,
        "newIdentifyNames": [
          "《鸣潮》官方"
        ],
        "postContent": "[{\"imgWidth\":0,\"children\":[{\"type\":1,\"content\":\"形似沧龙的大型残象，实为回音生物的聚合体。\",\"target\":\"\"}],\"imgHeight\":0,\"contentType\":1,\"content\":\"形似沧龙的大型残象，实为回音生物的聚合体。\"}]",
        "postId": "1581984356005531648",
        "postTitle": "《寰宇人类注疏：威胁集录》——刻托",
        "postType": 1,
        "reviewStatus": 1,
        "showTime": "12-14",
        "topicList": [
          {
            "postId": "1581984356005531648",
            "topicId": 452,
            "topicName": "归于暮乡的旧痂"
          },
          {
            "postId": "1581984356005531648",
            "topicId": 444,
            "topicName": "《鸣潮：永明的烬焰》"
          }
        ],
        "userHeadUrl": "https://
```

======================================================================
## 会话 567
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "3f3ef5de-6e1c-49a4-9402-3768644c45a9"
}
```

======================================================================
## 会话 568
**请求**:
```
POST https://api.kurobbs.com/user/notice/unReadCount HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "dynamicCount": 1,
    "hasNewDynamic": true,
    "hasNewHead": false,
    "haveNewNotice": true,
    "newMineCount": 0,
    "newNoticeCount": 52
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "9b8792a0-897d-46eb-a779-5d5e57a9748d"
}
```

======================================================================
## 会话 569
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 13:20:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "1c29eb1b-94e2-4b81-832f-2eff1724a64f"
}
```

======================================================================
## 会话 570
**请求**:
```
POST https://api.kurobbs.com/user/signIn/info HTTP/1.1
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
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

gameId=2
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "continueDays": 2,
    "hasSignIn": true
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "4903e224-f788-47f0-8005-c286f7c83a2e"
}
```

======================================================================
## 会话 571
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: A6 5A 2D 44 64 9E 1D 29 63 A6 F8 6B FF 8E FC 4D C3 1B F9 EF D4 D5 89 6F F1 A3 2A 2B 22 1D F7 08
"Time": 2006/4/1 0:36:54
SessionID: 87 1E 00 00 A0 1C FF B2 33 05 6C 1B 92 E0 9C 8F C6 F9 18 C5 3C 03 D8 7C 03 77 E5 21 2D CD 8C 08
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256

```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 572
**请求**:
```
GET wss://api.kurobbs.com:443/ws-community-websocket HTTP/1.1
appVersion: 4.0.0
sourse: android
token: <REDACTED_TOKEN>
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: EmXXPBd9pb/LgiV/s8mIXQ==
Sec-WebSocket-Version: 13
Host: api.kurobbs.com:443
Accept-Encoding: gzip
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 101 Switching Protocols`:
```json

```

======================================================================
## 会话 573
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 1A 1A C4 02 B3 65 F6 5F FE 66 42 2B 8C BB 51 80 64 F4 F3 DA 38 20 09 61 21 BE 77 79 45 1D 39 50
"Time": 1971/6/22 10:36:10
SessionID: 87 1E 00 00 A0 1C FF B2 33 05 6C 1B 92 E0 9C 8F C6 F9 18 C5 3C 03 D8 7C 03 77 E5 21 2D CD 8C 08
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 574
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: F3 8C 3C C8 12 F3 88 C6 23 22 AC F2 86 C3 0B 02 1D 54 B1 F8 F7 13 38 F4 8B F1 5D 79 5F A8 16 12
"Time": 2076/6/15 9:50:43
SessionID: 87 1E 00 00 A0 1C FF B2 33 05 6C 1B 92 E0 9C 8F C6 F9 18 C5 3C 03 D8 7C 03 77 E5 21 2D CD 8C 08
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 575
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 3F 7E CB EC B4 7A 08 A4 33 D1 CF B3 72 6C 93 85 ED 3A E3 37 4B E3 18 F6 E7 57 49 D5 80 BD 5E B6
"Time": 2095/11/22 8:11:43
SessionID: 87 1E 00 00 A0 1C FF B2 33 05 6C 1B 92 E0 9C 8F C6 F9 18 C5 3C 03 D8 7C 03 77 E5 21 2D CD 8C 08
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 576
**请求**:
```
CONNECT api.kurobbs.com:443 HTTP/1.1
Host: api.kurobbs.com:443
Connection: Keep-Alive
User-Agent: okhttp/3.11.0

A SSLv3-compatible ClientHello handshake was found. Fiddler extracted the parameters below.

Version: 3.3 (TLS/1.2)
Random: 82 BA D2 03 F0 9F 4F 42 37 5E 39 11 13 59 CD 99 71 CE F2 6D 11 86 53 C4 85 C5 92 C2 A6 30 BD A8
"Time": 1972/1/13 17:12:34
SessionID: 87 1E 00 00 A0 1C FF B2 33 05 6C 1B 92 E0 9C 8F C6 F9 18 C5 3C 03 D8 7C 03 77 E5 21 2D CD 8C 08
Extensions: 
	server_name	api.kurobbs.com
	extended_master_secret	empty
	renegotiation_info	00
	supported_groups	x25519 [0x1d], secp256r1 [0x17], secp384r1 [0x18]
	ec_point_formats	uncompressed [0x0]
	status_request	OCSP - Implicit Responder
	signature_algs	ecdsa_secp256r1_sha256, rsa_pss_rsae_sha256, rsa_pkcs1_sha256, ecdsa_secp384r1_sha384, rsa_pss_rsae_sha384, rsa_pkcs1_sha384, rsa_pss_rsae_sha512, rsa_pkcs1_sha512, rsa_pkcs1_sha1
Ciphers: 
	[C02B]	TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256
	[C02C]	TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
	[CCA9]	TLS_ECDHE_ECDSA_WITH_CHACHA20_POLY1305_SHA256
	[C02F]	TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
```
**响应** `HTTP/1.1 200 Connection Established`:
```json
Encrypted HTTPS traffic flows through this CONNECT tunnel. HTTPS Decryption is enabled in Fiddler, so decrypted sessions running in this tunnel will be shown in the Web Sessions list.

Secure Protocol: Tls13
Cipher: Aes256 256bits
Hash Algorithm: Sha384 ?bits
Key Exchange: None 255bits

== Server Certificate ==========
[Subject]
  CN=*.kurobbs.com

[Issuer]
  CN=Encryption Everywhere DV TLS CA - G2, OU=www.digicert.com, O=DigiCert Inc, C=US

[Serial Number]
  0326D8649F06256A48EBA086A354A217

[Not Before]
  2026/1/12 8:00:00

[Not After]
  2027/2/11 7:59:59

[Thumbprint]
  680A6184995F3729D948B3D3433EA166979DF5A6

[SubjectAltNames]
*.kurobbs.com, kurobbs.com

```

======================================================================
## 会话 577
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 578
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398453164",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "7fbd4a1c-5ff8-42cf-a94d-a60ac237ee36"
}
```

======================================================================
## 会话 579
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 13:20:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "3b0d290b-9a78-4a0f-8db4-5e89ecfddc2a"
}
```

======================================================================
## 会话 580
**请求**:
```
POST https://api.kurobbs.com/user/login/log HTTP/1.1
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
Content-Length: 0
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": true,
  "msg": "请求成功",
  "success": true,
  "traceId": "427e1a95-4db5-4fc0-a461-94615aa9e91c"
}
```

======================================================================
## 会话 581
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "28",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.041,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "2e79e1e5-6dbd-4420-bb9a-df0c0fce5da7"
}
```

======================================================================
## 会话 582
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "e89c1d0d-e295-4133-832e-8c8a2a0eb8ba"
}
```

======================================================================
## 会话 583
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "801391b2-99d5-414b-89a8-b4678c350d9e"
}
```

======================================================================
## 会话 584
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398457047",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "8c366985-8747-410e-8186-613cde29c62c"
}
```

======================================================================
## 会话 585
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 586
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 13:20:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "b0a5073b-b4b2-47dd-b05f-d4ae353c46a8"
}
```

======================================================================
## 会话 587
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "30",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.06,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "8827983a-4217-4376-880c-b050062f2b88"
}
```

======================================================================
## 会话 588
**请求**:
```
POST https://api.kurobbs.com/encourage/act/book/order/preVerify HTTP/1.1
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
Content-Length: 10
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

cursorId=0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "authCityIds": [],
    "hasNext": false,
    "maxId": "0",
    "orders": [],
    "verifier": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "75c29cb6-e5bb-42ac-a7ba-6c38c9144fd0"
}
```

======================================================================
## 会话 589
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "034cf7be-7c01-4f07-9712-e2217fbebb8d"
}
```

======================================================================
## 会话 591
**请求**:
```
GET https://api.kurobbs.com/config/dict/timingSwitch HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bindRoleGame2": true,
    "bindRoleGame3": true,
    "closeCommentGames": [],
    "closePostGames": [],
    "closeVideoPostGames": [],
    "enterVideoPostGame2": true,
    "enterVideoPostGame3": true,
    "modifyNickName": true,
    "modifySignature": true,
    "noticeCenterTryTimes": 5,
    "openCollectionSearch": false,
    "openGame3RoleBox": true,
    "openGameScan": true,
    "openRoleBox": true,
    "rollPageSize": 50,
    "systemTime": "1797398463427",
    "turnToGray": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5e564c9d-0c6d-4cb8-8c59-c8448aa1adb4"
}
```

======================================================================
## 会话 592
**请求**:
```
GET https://api.kurobbs.com/user/center/init HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookEnterInfo": {
      "bookEnterState": 1,
      "bookEnterUrl": "https://web-static.kurobbs.com/app-widgets/merch-pre-order/index.html#/home"
    },
    "cloudGamePageConfig": {
      "mcCloudConfig": {
        "bannerList": [
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_01.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_02.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_03.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_04.jpg",
          "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_banner_05.jpg"
        ],
        "buttonImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_button.png",
        "content": "\n《云·鸣潮》正式上线，登录即可获赠600分钟免费时长！\n\n《云·鸣潮》是跨平台开放世界动作游戏《鸣潮》的云游戏版本，仅需安装超小包体，一键下载秒启动，同时具备超高画质与帧率，给漂泊者们带来优质画面感和畅快的游戏体验。\n\n《鸣潮》是一款跨平台开放世界动作游戏，主打高自由度的动作战斗玩法与丰富多样的开放世界探索。而你，在这个世界苏醒的漂泊者，将在找回记忆、寻找自我身份的同时结识无数的共鸣者同伴，并和伙伴一起踏上改变这个世界的旅途。\n\n◆荣获The Game Awards2025玩家之声◆\n◆提名The Game Awards2025最佳移动游戏◆\n◆提名The Game Awards2024玩家之声◆\n◆提名The Game Awards2024最佳移动游戏◆\n\n◆游戏介绍◆\n漂泊的旅人，欢迎在这里醒来。\n涨落无声，我们的世界刚刚经历一场退潮。\n悲鸣降临，人类被旧日的法则遗留，文明于滩涂搁浅。\n但所有静默之后，是不遗余力的发声。\n随毁灭一同出现的异象，同样带来了新生，人类正与它们一起，开创全新纪元。\n而你——漂泊者，你的旅途才刚刚开始。\n或是邂逅并肩作战的伙伴，对峙无法想象的劲敌，或是吸纳改变自身的力量，揭露颠覆一切的真相，又或者，只是探索未曾目睹的奇观，尽可能延伸你能抵达的边界……我们无从知晓你将做出的选择，但我们期待你在灾厄余音中找到的答案。或许，你就是那个带领人类跨越滩涂的人。\n潮声循环往复，文明再度启程。\n请踏上，属于你的旅途。\n\n◆游戏特色◆\n——探索开放世界 / 世界失序 文明启于悲鸣之后\n《鸣潮》是一款开放世界游戏，拥有高机动性的探索体验。解放奔跑体力限制、蹬墙跑酷、自由翱翔、驾驶高机动性的科考摩托，享受无拘无束的开放世界探索。作为在索拉里斯的世界苏醒的漂泊者，你将在这个无边开放世界中开启一段找回回忆、寻找自我身份的旅程。\n\n——极致动作体验 / 行云流水 体验高速流畅战斗\n作为一款动作游戏，《鸣潮》拥有高速且流畅的战斗体验，在战斗中轻松使用极限闪避、逆势回击、声骸协战、特色的QTE等玩法，让每一场战斗酣畅淋漓。\n\n——沉浸式剧情演出 / 细腻视听 见证每个动人故事\n《鸣潮》致力于玩家提供优质的游戏声画体验，通过高品质的剧情、音乐、动画演出，让每一位漂泊者在《鸣潮》的索拉里斯世界中沉浸式体验每一个动人的故事。\n\n——结识共鸣者同伴 / 共鸣觉醒 旅途之中结伴同行\n在旅途中，你将结识许多能力各异的共鸣者伙伴，陪伴你一同探索未知的未来。每位共鸣者都有着各自独特的个性与能力，为你的《鸣潮》之旅提供不可或缺的助力。\n\n◆关注我们◆\n官方网站：https://mc.kurogames.com/\n官方微博：@鸣潮\n官方微信：鸣潮\n官方抖音：鸣潮\n\n【app访问权限相关】\n在使用该app时，为了提供以下服务需要向您获取以下应用权限。\n【可选择的访问权限】\n-相册：用于上传、下载或分享图片，例如将图片保存至本机相册。\n-麦克风：用于通过发送语音消息及录制视频等方式反馈问题。\n-相机：用于通过拍照、录像等方式反馈问题和扫描二维码。\n*对于可选择权限，即使您不同意获取该权限，也可以正常使用该app。\n【访问权限同意的撤回方法】\n设置→隐私与安全性→选择相应的访问权限→选择同意或撤销访问权限",
        "icon": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_icon.png",
        "lineImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_line.png",
        "subTitle": "鸣潮往复 文明不屈",
        "title": "云·鸣潮",
        "topImg": "https://prod-alicdn-community.kurobbs.com/landing-page/cloud_game_mc_top.png"
      }
    },
    "creatorLink": "https://web-static.kurobbs.com/creator-certification/index.html",
    "gameEnterState": 1,
    "headSettingPage": "https://web-static.kurobbs.com/app-widgets/avatar-handler/index.html",
    "humanHelpEnterState": 1,
    "humanHelpInfo": {
      "game2HelpUrl": "https://web-static.kurogame.com/shared/zhichi-cs/index.
```

======================================================================
## 会话 593
**请求**:
```
POST https://api.kurobbs.com/user/role/findUserDefaultRole HTTP/1.1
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
Content-Length: 20
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

queryUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "defaultRoleList": [
      {
        "achievementCount": 41,
        "actionRecoverSwitch": false,
        "activeDay": 19,
        "fashionCollectionPercent": 0,
        "gameHeadUrl": "https://prod-alicdn-community.kurobbs.com/game/icon/Aki.png",
        "gameId": 3,
        "gameLevel": "30",
        "headPhotoUrl": "https://web-static.kurobbs.com/adminConfig/139/profile_picture/1752062027180.png",
        "id": "4770176",
        "isDefault": true,
        "phantomPercent": 0.06,
        "roleId": "10**28",
        "roleName": "星**子",
        "roleNum": 9,
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "serverName": "鸣潮",
        "userId": "25**43",
        "widgetHasPull": false
      }
    ],
    "hasDefaultRole": false,
    "hideRole": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "0204b881-f678-4dee-90ac-ef56186fe540"
}
```

======================================================================
## 会话 594
**请求**:
```
POST https://api.kurobbs.com/user/mineV2 HTTP/1.1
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
Content-Length: 19
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0

viewUserId=25**43
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "bookHasNew": false,
    "bookOrderChange": false,
    "mine": {
      "collectCount": 0,
      "commentCount": 0,
      "fansCount": 0,
      "followCount": 3,
      "gender": 3,
      "goldNum": 3650,
      "headId": 246,
      "headUrl": "https://prod-alicdn-community.kurobbs.com/avatar/20260921/b4431a5358dd452191f473babb77ca7020260921.png",
      "hiddenFans": 0,
      "ipRegion": "四川",
      "isFollow": 0,
      "isLoginUser": 1,
      "isMute": 0,
      "lastLoginModelType": "V**A",
      "lastLoginTime": "2026-12-16 13:20:53",
      "likeCount": 0,
      "mobile": "158****7478",
      "postCount": 0,
      "registerTime": "2024.09.09",
      "signature": "梓喻不知道捏",
      "signatureReview": "梓喻不知道捏",
      "signatureReviewStatus": 1,
      "status": 0,
      "userId": "25**43",
      "userName": "星**1"
    }
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "4ede067e-29b3-4ec7-ad3a-7f88b98cbee2"
}
```

======================================================================
## 会话 595
**请求**:
```
GET https://api.kurobbs.com/forum/identify/qualification HTTP/1.1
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
Host: api.kurobbs.com
Connection: Keep-Alive
Accept-Encoding: gzip
Cookie: user_token=<REDACTED_TOKEN>; acw_tc=966c34c2-42a7-41aa-abf1-ed336d67f44b50d4bb504458a70d3916ec812be4661b
User-Agent: okhttp/3.11.0
```
**响应** `HTTP/1.1 200 OK`:
```json
{
  "code": 200,
  "data": {
    "pass": false
  },
  "msg": "请求成功",
  "success": true,
  "traceId": "5b8b7159-f198-45e1-8a36-ad0711487d40"
}
```
