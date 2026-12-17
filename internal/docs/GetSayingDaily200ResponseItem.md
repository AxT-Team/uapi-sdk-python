# GetSayingDaily200ResponseItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**author** | **str** | 作者 | [optional] 
**category** | **str** | 所属分类 | [optional] 
**content** | **str** | 语料正文 | [optional] 
**content_length** | **int** | 正文长度 | [optional] 
**corpus** | **str** | 所属语料库 | [optional] 
**created_at** | **str** | 创建时间 | [optional] 
**matched_tags** | **List[str]** | 命中的标签列表 | [optional] 
**source** | **str** | 出处/来源 | [optional] 
**uuid** | **str** | 语料唯一标识 | [optional] 

## Example

```python
from uapi.models.get_saying_daily200_response_item import GetSayingDaily200ResponseItem

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingDaily200ResponseItem from a JSON string
get_saying_daily200_response_item_instance = GetSayingDaily200ResponseItem.from_json(json)
# print the JSON string representation of the object
print(GetSayingDaily200ResponseItem.to_json())

# convert the object into a dict
get_saying_daily200_response_item_dict = get_saying_daily200_response_item_instance.to_dict()
# create an instance of GetSayingDaily200ResponseItem from a dict
get_saying_daily200_response_item_from_dict = GetSayingDaily200ResponseItem.from_dict(get_saying_daily200_response_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


