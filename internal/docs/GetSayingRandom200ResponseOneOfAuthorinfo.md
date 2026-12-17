# GetSayingRandom200ResponseOneOfAuthorinfo

作者扩展信息，部分语料返回。

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bio** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**link** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_saying_random200_response_one_of_authorinfo import GetSayingRandom200ResponseOneOfAuthorinfo

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingRandom200ResponseOneOfAuthorinfo from a JSON string
get_saying_random200_response_one_of_authorinfo_instance = GetSayingRandom200ResponseOneOfAuthorinfo.from_json(json)
# print the JSON string representation of the object
print(GetSayingRandom200ResponseOneOfAuthorinfo.to_json())

# convert the object into a dict
get_saying_random200_response_one_of_authorinfo_dict = get_saying_random200_response_one_of_authorinfo_instance.to_dict()
# create an instance of GetSayingRandom200ResponseOneOfAuthorinfo from a dict
get_saying_random200_response_one_of_authorinfo_from_dict = GetSayingRandom200ResponseOneOfAuthorinfo.from_dict(get_saying_random200_response_one_of_authorinfo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


