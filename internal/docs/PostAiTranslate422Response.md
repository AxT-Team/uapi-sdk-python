# PostAiTranslate422Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**is_batch** | **bool** | 是否为批量翻译请求。 | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from uapi.models.post_ai_translate422_response import PostAiTranslate422Response

# TODO update the JSON string below
json = "{}"
# create an instance of PostAiTranslate422Response from a JSON string
post_ai_translate422_response_instance = PostAiTranslate422Response.from_json(json)
# print the JSON string representation of the object
print(PostAiTranslate422Response.to_json())

# convert the object into a dict
post_ai_translate422_response_dict = post_ai_translate422_response_instance.to_dict()
# create an instance of PostAiTranslate422Response from a dict
post_ai_translate422_response_from_dict = PostAiTranslate422Response.from_dict(post_ai_translate422_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


