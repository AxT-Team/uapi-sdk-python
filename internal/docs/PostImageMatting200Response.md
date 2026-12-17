# PostImageMatting200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | **str** | 实际响应的图片格式。 | [optional] 
**height** | **int** | 结果图片的实际高度（像素）。 | [optional] 
**image_base64** | **str** | 处理后的结果图片 Base64 字符串（不含 Data URI 前缀，可直接渲染或保存）。 | [optional] 
**image_name** | **str** | 结果图片文件名。仅当请求中传入了 image_name 或上传了 file 时才会返回。 | [optional] 
**matting_ms** | **float** | 图像抠图推理的耗时，单位毫秒。 | [optional] 
**model** | **str** | 本次推理实际命中的分割模型。 | [optional] 
**output** | **str** | 实际使用的输出模式。 | [optional] 
**width** | **int** | 结果图片的实际宽度（像素）。 | [optional] 

## Example

```python
from uapi.models.post_image_matting200_response import PostImageMatting200Response

# TODO update the JSON string below
json = "{}"
# create an instance of PostImageMatting200Response from a JSON string
post_image_matting200_response_instance = PostImageMatting200Response.from_json(json)
# print the JSON string representation of the object
print(PostImageMatting200Response.to_json())

# convert the object into a dict
post_image_matting200_response_dict = post_image_matting200_response_instance.to_dict()
# create an instance of PostImageMatting200Response from a dict
post_image_matting200_response_from_dict = PostImageMatting200Response.from_dict(post_image_matting200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


