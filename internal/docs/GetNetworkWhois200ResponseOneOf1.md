# GetNetworkWhois200ResponseOneOf1

### JSON格式响应 当 `format=json` 时，`whois` 字段返回结构化的JSON对象。  > [!NOTE] > **注意**：返回的具体字段可能因域名注册局和隐私保护设置而异。某些敏感信息可能会被部分隐藏或标记为 `REDACTED FOR PRIVACY`。

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**registered** | **bool** | 域名当前是否已注册。未注册域名仍返回 HTTP 200，并保留原始 WHOIS 文本。 | [optional] 
**whois** | **object** | 结构化 WHOIS 信息，返回经过解析的 JSON 对象，通常包含域名信息、注册商信息、注册人信息以及注册日期、更新时间、到期时间等字段。 有些字段会因域名注册局和隐私保护设置而有所不同噢。 | [optional] 

## Example

```python
from uapi.models.get_network_whois200_response_one_of1 import GetNetworkWhois200ResponseOneOf1

# TODO update the JSON string below
json = "{}"
# create an instance of GetNetworkWhois200ResponseOneOf1 from a JSON string
get_network_whois200_response_one_of1_instance = GetNetworkWhois200ResponseOneOf1.from_json(json)
# print the JSON string representation of the object
print(GetNetworkWhois200ResponseOneOf1.to_json())

# convert the object into a dict
get_network_whois200_response_one_of1_dict = get_network_whois200_response_one_of1_instance.to_dict()
# create an instance of GetNetworkWhois200ResponseOneOf1 from a dict
get_network_whois200_response_one_of1_from_dict = GetNetworkWhois200ResponseOneOf1.from_dict(get_network_whois200_response_one_of1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


