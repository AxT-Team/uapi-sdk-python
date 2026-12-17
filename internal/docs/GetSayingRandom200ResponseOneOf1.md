# GetSayingRandom200ResponseOneOf1

包装对象。外层字段随 mode 不同而不同，语录本体统一放在 item 中。

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_time** | **str** | 仅 moment 模式返回，服务器当前时间，ISO 8601 格式。 | [optional] 
**var_date** | **str** | 仅 daily 模式返回，对应日期，格式 YYYY-MM-DD。 | [optional] 
**item** | [**GetSayingRandom200ResponseOneOf1Item**](GetSayingRandom200ResponseOneOf1Item.md) |  | [optional] 
**mode** | **str** | 当前运行模式。 | [optional] 
**scene** | [**GetSayingRandom200ResponseOneOf1Scene**](GetSayingRandom200ResponseOneOf1Scene.md) |  | [optional] 
**seed** | **str** | 当次结果的确定性种子。 | [optional] 
**time_segment** | **str** | 仅 moment 模式返回，命中的时段标识。 | [optional] 

## Example

```python
from uapi.models.get_saying_random200_response_one_of1 import GetSayingRandom200ResponseOneOf1

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingRandom200ResponseOneOf1 from a JSON string
get_saying_random200_response_one_of1_instance = GetSayingRandom200ResponseOneOf1.from_json(json)
# print the JSON string representation of the object
print(GetSayingRandom200ResponseOneOf1.to_json())

# convert the object into a dict
get_saying_random200_response_one_of1_dict = get_saying_random200_response_one_of1_instance.to_dict()
# create an instance of GetSayingRandom200ResponseOneOf1 from a dict
get_saying_random200_response_one_of1_from_dict = GetSayingRandom200ResponseOneOf1.from_dict(get_saying_random200_response_one_of1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


