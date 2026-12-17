# GetSocialQqGroupinfo200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_member_num** | **int** | 活跃成员数（可选，部分群有此数据） | [optional] 
**avatar_url** | **str** | 群头像URL（标准尺寸100x100） | [optional] 
**cert_text** | **str** | 认证说明文本（可选） | [optional] 
**cert_type** | **int** | 认证类型（0&#x3D;未认证，可选） | [optional] 
**create_time** | **int** | 建群时间戳（Unix时间戳，可选） | [optional] 
**create_time_str** | **str** | 建群时间格式化字符串（可选） | [optional] 
**description** | **str** | 群描述/简介 | [optional] 
**group_grade** | **int** | 群等级（可选） | [optional] 
**group_id** | **str** | 群号 | [optional] 
**group_memo** | **str** | 群公告/简介（可选） | [optional] 
**group_name** | **str** | 群名称 | [optional] 
**join_qrcode** | **str** | 加群二维码图片 URL（内容同 &#x60;join_url&#x60;） | [optional] 
**join_url** | **str** | 加群链接 | [optional] 
**last_updated** | **str** | 最后更新时间（ISO 8601格式） | [optional] 
**max_member_count** | **int** | 最大成员数 | [optional] 
**member_count** | **int** | 当前成员数 | [optional] 
**owner_uid** | **str** | 群主UID（可选） | [optional] 
**owner_uin** | **str** | 群主QQ号（可选） | [optional] 
**tag** | **str** | 群标签 | [optional] 

## Example

```python
from uapi.models.get_social_qq_groupinfo200_response import GetSocialQqGroupinfo200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSocialQqGroupinfo200Response from a JSON string
get_social_qq_groupinfo200_response_instance = GetSocialQqGroupinfo200Response.from_json(json)
# print the JSON string representation of the object
print(GetSocialQqGroupinfo200Response.to_json())

# convert the object into a dict
get_social_qq_groupinfo200_response_dict = get_social_qq_groupinfo200_response_instance.to_dict()
# create an instance of GetSocialQqGroupinfo200Response from a dict
get_social_qq_groupinfo200_response_from_dict = GetSocialQqGroupinfo200Response.from_dict(get_social_qq_groupinfo200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


