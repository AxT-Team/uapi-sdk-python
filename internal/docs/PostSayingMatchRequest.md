# PostSayingMatchRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** | 分类过滤（逗号分隔） | [optional] 
**limit** | **int** | 返回条数上限 | [optional] 
**source** | **str** | 语料库过滤（逗号分隔） | [optional] 
**tag** | **str** | 标签过滤（逗号分隔） | [optional] 
**text** | **str** | 待匹配的输入文本 | 

## Example

```python
from uapi.models.post_saying_match_request import PostSayingMatchRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostSayingMatchRequest from a JSON string
post_saying_match_request_instance = PostSayingMatchRequest.from_json(json)
# print the JSON string representation of the object
print(PostSayingMatchRequest.to_json())

# convert the object into a dict
post_saying_match_request_dict = post_saying_match_request_instance.to_dict()
# create an instance of PostSayingMatchRequest from a dict
post_saying_match_request_from_dict = PostSayingMatchRequest.from_dict(post_saying_match_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


