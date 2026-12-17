# GetMiscPhoneinfo200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**area_code** | **str** | 归属城市的固定电话区号，带前导 0 的字符串（如 &#x60;010&#x60;、&#x60;0755&#x60;）。直辖市统一返回北京 &#x60;010&#x60;、上海 &#x60;021&#x60;、天津 &#x60;022&#x60;、重庆 &#x60;023&#x60;；港澳台、特殊号段或无法识别城市时返回空字符串。 | [optional] 
**city** | **str** |  | [optional] 
**province** | **str** |  | [optional] 
**sp** | **str** | 运营商名称。 | [optional] 

## Example

```python
from uapi.models.get_misc_phoneinfo200_response import GetMiscPhoneinfo200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetMiscPhoneinfo200Response from a JSON string
get_misc_phoneinfo200_response_instance = GetMiscPhoneinfo200Response.from_json(json)
# print the JSON string representation of the object
print(GetMiscPhoneinfo200Response.to_json())

# convert the object into a dict
get_misc_phoneinfo200_response_dict = get_misc_phoneinfo200_response_instance.to_dict()
# create an instance of GetMiscPhoneinfo200Response from a dict
get_misc_phoneinfo200_response_from_dict = GetMiscPhoneinfo200Response.from_dict(get_misc_phoneinfo200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


