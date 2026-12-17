# GetDictionarySuggest200ResponseSuggestionsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**meaning** | **str** | 简短释义（部分词汇可能没有释义） | [optional] 
**word** | **str** | 推荐的候选单词 | [optional] 

## Example

```python
from uapi.models.get_dictionary_suggest200_response_suggestions_inner import GetDictionarySuggest200ResponseSuggestionsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetDictionarySuggest200ResponseSuggestionsInner from a JSON string
get_dictionary_suggest200_response_suggestions_inner_instance = GetDictionarySuggest200ResponseSuggestionsInner.from_json(json)
# print the JSON string representation of the object
print(GetDictionarySuggest200ResponseSuggestionsInner.to_json())

# convert the object into a dict
get_dictionary_suggest200_response_suggestions_inner_dict = get_dictionary_suggest200_response_suggestions_inner_instance.to_dict()
# create an instance of GetDictionarySuggest200ResponseSuggestionsInner from a dict
get_dictionary_suggest200_response_suggestions_inner_from_dict = GetDictionarySuggest200ResponseSuggestionsInner.from_dict(get_dictionary_suggest200_response_suggestions_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


