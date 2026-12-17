# GetDictionarySuggest200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**query** | **str** |  | [optional] 
**suggestions** | [**List[GetDictionarySuggest200ResponseSuggestionsInner]**](GetDictionarySuggest200ResponseSuggestionsInner.md) |  | [optional] 

## Example

```python
from uapi.models.get_dictionary_suggest200_response import GetDictionarySuggest200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetDictionarySuggest200Response from a JSON string
get_dictionary_suggest200_response_instance = GetDictionarySuggest200Response.from_json(json)
# print the JSON string representation of the object
print(GetDictionarySuggest200Response.to_json())

# convert the object into a dict
get_dictionary_suggest200_response_dict = get_dictionary_suggest200_response_instance.to_dict()
# create an instance of GetDictionarySuggest200Response from a dict
get_dictionary_suggest200_response_from_dict = GetDictionarySuggest200Response.from_dict(get_dictionary_suggest200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


