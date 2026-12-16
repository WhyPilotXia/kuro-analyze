# 签到端点存活探测（不需要真实账号，验证接口是否改版）
# 预期: code=220 表示端点存在，只是缺 token / 登录过期
$common = @(
    "-H", "content-type: application/x-www-form-urlencoded",
    "-H", "source: android",
    "-H", "version: 4.0.0",
    "-H", "user-agent: okhttp/3.11.0"
)

"--- 库街区签到 /user/signIn ---"
curl.exe -s -X POST "https://api.kurobbs.com/user/signIn" @common -d "gameId=2" --max-time 15
""

"--- 游戏签到 /encourage/signIn/v2 ---"
curl.exe -s -X POST "https://api.kurobbs.com/encourage/signIn/v2" @common `
    -H "token: dummy" `
    -d "gameId=3&serverId=1&roleId=1&userId=1&reqMonth=12" --max-time 15
""
