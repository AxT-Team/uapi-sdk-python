# GetBillingBalance200ResponseLimitsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**remaining** | **int** |  | [optional] 
**reset_after_seconds** | **int** |  | [optional] 
**reset_at** | **str** |  | [optional] 
**unit** | **str** |  | [optional] 
**used** | **int** |  | [optional] 
**window_seconds** | **int** |  | [optional] 

## Example

```python
from uapi.models.get_billing_balance200_response_limits_inner import GetBillingBalance200ResponseLimitsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetBillingBalance200ResponseLimitsInner from a JSON string
get_billing_balance200_response_limits_inner_instance = GetBillingBalance200ResponseLimitsInner.from_json(json)
# print the JSON string representation of the object
print(GetBillingBalance200ResponseLimitsInner.to_json())

# convert the object into a dict
get_billing_balance200_response_limits_inner_dict = get_billing_balance200_response_limits_inner_instance.to_dict()
# create an instance of GetBillingBalance200ResponseLimitsInner from a dict
get_billing_balance200_response_limits_inner_from_dict = GetBillingBalance200ResponseLimitsInner.from_dict(get_billing_balance200_response_limits_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


