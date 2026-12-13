# Tensor limits by data type

## 2-bit tensor format data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`Int2`](https://developer.apple.com/documentation/metal/mtltensordatatype/int2) | 1 … 16 | 32 elements | 512 elements | 4 elements | 128 bytes | Yes |
| [`UInt2`](https://developer.apple.com/documentation/metal/mtltensordatatype/uint2) | 1 … 16 | 32 elements | 512 elements | 4 elements | 128 bytes | Yes |

## 4-bit tensor format data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`MetalFloat4E2M1`](https://developer.apple.com/documentation/metal/mtltensordatatype/metalfloat4e2m1) | 1 … 16 | 32 elements | 256 elements | 2 elements | 128 bytes | Yes |
| [`Int4`](https://developer.apple.com/documentation/metal/mtltensordatatype/int4) | 1 … 16 | 32 elements | 256 elements | 2 elements | 128 bytes | Yes |
| [`UInt4`](https://developer.apple.com/documentation/metal/mtltensordatatype/uint4) | 1 … 16 | 32 elements | 256 elements | 2 elements | 128 bytes | Yes |

## 8-bit tensor format data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`MetalFloat8E5M2`](https://developer.apple.com/documentation/metal/mtltensordatatype/metalfloat8e5m2) | 1 … 16 | 32 elements | 128 elements | 1 element | 128 bytes | Yes |
| [`MetalFloat8E4M3`](https://developer.apple.com/documentation/metal/mtltensordatatype/metalfloat8e4m3) | 1 … 16 | 32 elements | 128 elements | 1 element | 128 bytes | Yes |

## 8-bit tensor ordinary data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`Int8`](https://developer.apple.com/documentation/metal/mtltensordatatype/int8) | 0 … 16 | 1 element | 1 element | 1 element | 1 byte | Yes |
| [`UInt8`](https://developer.apple.com/documentation/metal/mtltensordatatype/uint8) | 0 … 16 | 1 element | 1 element | 1 element | 1 byte | Yes |

## 16-bit tensor ordinary data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`Float16`](https://developer.apple.com/documentation/metal/mtltensordatatype/float16) | 0 … 16 | 1 element | 1 element | 1 element | 2 bytes | No |
| [`BFloat16`](https://developer.apple.com/documentation/metal/mtltensordatatype/bfloat16) | 0 … 16 | 1 element | 1 element | 1 element | 2 bytes | No |
| [`Int16`](https://developer.apple.com/documentation/metal/mtltensordatatype/int16) | 0 … 16 | 1 element | 1 element | 1 element | 2 bytes | No |
| [`UInt16`](https://developer.apple.com/documentation/metal/mtltensordatatype/uint16) | 0 … 16 | 1 element | 1 element | 1 element | 2 bytes | No |

## 32-bit tensor ordinary data types

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`Float32`](https://developer.apple.com/documentation/metal/mtltensordatatype/float32) | 0 … 16 | 1 element | 1 element | 1 element | 4 bytes | No |
| [`Int32`](https://developer.apple.com/documentation/metal/mtltensordatatype/int32) | 0 … 16 | 1 element | 1 element | 1 element | 4 bytes | No |
| [`UInt32`](https://developer.apple.com/documentation/metal/mtltensordatatype/uint32) | 0 … 16 | 1 element | 1 element | 1 element | 4 bytes | No |

## Tensor block scale data types<sup>6</sup>

| Tensor limits | Rank<sup>1</sup> | Row size<br>alignment<sup>2</sup> | Row stride alignment<sup>3</sup> | Slice offset and size<br>alignment<sup>4</sup> | Buffer<br>offset<br>alignment<sup>5</sup> | Supports<br>block<br>scaling |
|---|---|---|---|---|---|---|
| [`MetalFloat8UE8M0`](https://developer.apple.com/documentation/metal/mtltensordatatype/metalfloat8ue8m0) | N/A | N/A | N/A | 1 element | 128 bytes | N/A |

1. Create [`MTLTensorExtents`](https://developer.apple.com/documentation/metal/mtltensorextents) with [`rank`](https://developer.apple.com/documentation/metal/mtltensorextents/rank) in this range. The range is inclusive of both ends.
2. When tensor rank is greater than 0, set `dimensions.extents[0]` to a multiple of this value. Always set [`strides.extents[0]`](https://developer.apple.com/documentation/metal/mtltensorextents/extents) to 1.
3. When tensor rank is greater than 1, set [`strides.extents[1]`](https://developer.apple.com/documentation/metal/mtltensorextents/extents) to a multiple of this value. If the tensor usage includes [`MTLTensorUsage.machineLearning`](https://developer.apple.com/documentation/metal/mtltensorusage/machinelearning), set it to a value that is also a multiple of 64 bytes divided by the element size.
4. Set [`extents[0]`](https://developer.apple.com/documentation/metal/mtltensorextents/extents) of origin and dimension parameters of [`copy`](https://developer.apple.com/documentation/metal/mtl4computecommandencoder/copy%28sourcetensor:sourceorigin:sourcedimensions:destinationtensor:destinationorigin:destinationdimensions:%29), [`MTLTensor.getBytes`](https://developer.apple.com/documentation/metal/mtltensor) and [`MTLTensor.replace`](https://developer.apple.com/documentation/metal/mtltensor) to a multiple of this value.
5. When creating a tensor or tensor plane over an existing buffer, set the buffer offset to a multiple of this value. If the tensor usage includes [`MTLTensorUsage.machineLearning`](https://developer.apple.com/documentation/metal/mtltensorusage/machinelearning), set it to a value that is also a multiple of 64 bytes.
6. Use these formats for auxiliary tensor planes with type [`MTLTensorPlaneType.scales`](https://developer.apple.com/documentation/metal/mtltensorplanetype). The rank, row size and row stride of the scales plane are implied by the configuration of the data plane.

---
[← Texture buffer pixel formats](05-texture-buffer-pixel-formats.md) · [↑ Contents](README.md)
