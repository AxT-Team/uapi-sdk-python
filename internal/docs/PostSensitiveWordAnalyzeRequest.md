# PostSensitiveWordAnalyzeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**keyword** | **str** | 要分析的单个关键词。最长 1,000 字符。 | [optional] 
**keywords** | **List[str]** | 待分析的关键词列表（兼容批量模式，单条最多 1000 字符，整次请求合计最多 20000 字符；若同时传入 keyword 则优先使用 keyword）。 | [optional] 

## Example

```python
from uapi.models.post_sensitive_word_analyze_request import PostSensitiveWordAnalyzeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostSensitiveWordAnalyzeRequest from a JSON string
post_sensitive_word_analyze_request_instance = PostSensitiveWordAnalyzeRequest.from_json(json)
# print the JSON string representation of the object
print(PostSensitiveWordAnalyzeRequest.to_json())

# convert the object into a dict
post_sensitive_word_analyze_request_dict = post_sensitive_word_analyze_request_instance.to_dict()
# create an instance of PostSensitiveWordAnalyzeRequest from a dict
post_sensitive_word_analyze_request_from_dict = PostSensitiveWordAnalyzeRequest.from_dict(post_sensitive_word_analyze_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


