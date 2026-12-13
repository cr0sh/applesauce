# Texture buffer pixel formats

These tables list the pixel formats that texture buffers support, and the GPU’s read/write access to textures with those formats:

- All: The GPU can use the following accesses for a texture buffer with the pixel format:
  - Read: The GPU can use `read` access for a texture buffer with the pixel format.
  - Write: The GPU can use `write` access for a texture buffer with the pixel format.
  - Read/write: The GPU can use `read_write` access for a texture buffer with the pixel format.<sup>1</sup>

**Note**

The GPU capabilities are generally the same across all hardware families, but some GPUs have additional options.

## Ordinary 8-bit pixel formats

| Format | Access |
|---|---|
| A8Unorm | All |
| R8Unorm | All |
| R8Snorm | Read<br>Write |
| R8Uint<br>R8Sint | All |

## Ordinary 16-bit pixel formats

| Format | Access |
|---|---|
| R16Unorm<br>R16Snorm | Read<br>Write |
| R16Uint<br>R16Sint | All |
| R16Float | All |
| RG8Unorm | Read<br>Write |
| RG8Snorm | Read<br>Write |
| RG8Uint<br>RG8Sint | Read<br>Write |

## Ordinary 24-bit pixel formats

| Format | Access |
|---|---|
| RGB8Unorm<br>RGB8Snorm | Read |
| RGB8Uint<br>RGB8Sint | Read |

## Ordinary 32-bit pixel formats

| Format | Access |
|---|---|
| R32Uint<br>R32Sint | All<sup>2</sup> |
| R32Float | All |
| RG16Unorm<br>RG16Snorm | Read<br>Write |
| RG16Uint<br>RG16Sint | Read<br>Write |
| RG16Float | Read<br>Write |
| RGBA8Unorm | All |
| RGBA8Snorm | Read<br>Write |
| RGBA8Uint<br>RGBA8Sint | All |
| BGRA8Unorm | Read |

## Packed 32-bit pixel formats

| Format | Access |
|---|---|
| RGB10A2Unorm | Read<br>Write |
| RGB10A2Uint | Read<br>Write |
| RG11B10Float | Read<br>Write |

## Ordinary 48-bit pixel formats

| Format | Access |
|---|---|
| RGB16Float | Read |
| RGB16Unorm<br>RGB16Snorm | Read |
| RGB16Uint<br>RGB16Sint | Read |

## Ordinary 64-bit pixel formats

| Format | Access |
|---|---|
| RG32Uint<br>RG32Sint | Read<br>Write |
| RG32Float | Read<br>Write |
| RGBA16Unorm<br>RGBA16Snorm | Read<br>Write |
| RGBA16Uint<br>RGBA16Sint | All |
| RGBA16Float | All |

## Ordinary 96-bit pixel formats

| Format | Access |
|---|---|
| RGB32Float | Read |
| RGB32Uint<br>RGB32Sint | Read |

## Ordinary 128-bit pixel formats

| Format | Access |
|---|---|
| RGBA32Uint<br>RGBA32Sint | All |
| RGBA32Float | All |

1. GPUs with the Tier 2 feature set support `read_write` access to textures. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.readWriteTextureSupport`](https://developer.apple.com/documentation/metal/mtldevice/readwritetexturesupport) property at runtime.
2. GPUs that support texture atomics (see feature availability by GPU family) also support atomics in read/write texture buffers with this pixel format.

---
[← Texture capabilities by pixel format](04-texture-capabilities-by-pixel-format.md) · [↑ Contents](README.md) · [Tensor limits by data type →](06-tensor-limits-by-data-type.md)
