# GetGameMinecraftBedrockstatus200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**edition** | **str** | 服务端类型标识，MCPE 代表基岩版，MCEE 代表教育版。 | [optional] 
**gamemode** | **str** | 服务器的默认游戏模式。 | [optional] 
**ip** | **str** | 服务器域名解析后的 IP 地址。 | [optional] 
**latency_ms** | **int** | 云端接口服务器到目标服务器的网络测速耗时（毫秒）。 | [optional] 
**max_players** | **int** | 服务器配置的最大玩家容量（大型服务器常伪造此数值以显示热度）。 | [optional] 
**motd_clean** | **str** | 第一行 MOTD 的纯文本格式。 | [optional] 
**motd_html** | **str** | 第一行 MOTD 的 HTML 渲染格式，内置的颜色码已被转为内联样式，可直接在前端渲染展示。 | [optional] 
**online** | **bool** | 服务器当前是否在线。为 false 时其余字段均不会被返回。 | [optional] 
**players** | **int** | 当前在线的玩家数量。 | [optional] 
**port** | **int** | 实际查询的基岩版端口。 | [optional] 
**port_v4** | **int** | 服务端广播的 IPv4 端口（部分服务器可能不返回此字段）。 | [optional] 
**port_v6** | **int** | 服务端广播的 IPv6 端口（部分服务器可能不返回此字段）。 | [optional] 
**protocol** | **int** | 基岩版底层的网络协议版本号。 | [optional] 
**server_guid** | **str** | 服务端唯一的 GUID（以字符串格式返回，防止 JavaScript 大整数精度丢失）。 | [optional] 
**sub_motd_clean** | **str** | 第二行 MOTD 的纯文本格式。 | [optional] 
**sub_motd_html** | **str** | 基岩版特有的第二行 MOTD 的 HTML 渲染格式（部分服务器此字段可能为空）。 | [optional] 
**version** | **str** | 服务端上报的版本字符串。注意：部分服务器可能会将此字段修改为任意的广告文本。 | [optional] 

## Example

```python
from uapi.models.get_game_minecraft_bedrockstatus200_response import GetGameMinecraftBedrockstatus200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetGameMinecraftBedrockstatus200Response from a JSON string
get_game_minecraft_bedrockstatus200_response_instance = GetGameMinecraftBedrockstatus200Response.from_json(json)
# print the JSON string representation of the object
print(GetGameMinecraftBedrockstatus200Response.to_json())

# convert the object into a dict
get_game_minecraft_bedrockstatus200_response_dict = get_game_minecraft_bedrockstatus200_response_instance.to_dict()
# create an instance of GetGameMinecraftBedrockstatus200Response from a dict
get_game_minecraft_bedrockstatus200_response_from_dict = GetGameMinecraftBedrockstatus200Response.from_dict(get_game_minecraft_bedrockstatus200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


