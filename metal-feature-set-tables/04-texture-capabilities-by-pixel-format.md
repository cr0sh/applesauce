# Texture capabilities by pixel format

This table lists the GPU’s texture capabilities for each pixel format:

- Atomic: The GPU can use atomic operations on textures with the pixel format.
- All: The GPU has the following texture capabilities for the pixel format:
  - Filter: The GPU can filter a texture with the pixel format during sampling.
  - Write: The GPU can write to a texture on a per-pixel basis with the pixel format.<sup>2</sup>
  - Color: The GPU can use a texture with the pixel format as a color render target.
  - Blend: The GPU can blend a texture with the pixel format.
  - MSAA: The GPU can use a texture with the pixel format as a destination for multisample antialias (MSAA) data.
  - Sparse: The GPU supports sparse-texture allocations for textures with the pixel format. Sparse isn’t included in All for the `Apple2` through `Apple5` family columns, because those GPUs don’t support the sparse texture feature.
  - Resolve: The GPU can use a texture with the pixel format as a source for multisample antialias (MSAA) resolve operations.

**Note**

All graphics and compute kernels can read or sample a texture with any pixel format.

## Ordinary 8-bit pixel formats

Texture capabilities for ordinary 8-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `A8Unorm`<sup>2,3</sup> | Filter | All | All | All | All | All | All | All | All | All |
| `R8Unorm`<sup>2</sup> | All | All | All | All | All | All | All | All | All | All |
| `R8Unorm_sRGB` | All | All | All | All | All | All | All | All | All | All |
| `R8Snorm` | All | All | All | All | All | All | All | All | All | All |
| `R8Uint`<sup>2</sup><br>`R8Sint`<sup>2</sup> | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |

## Ordinary 16-bit pixel formats

Texture capabilities for ordinary 16-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `R16Unorm`<br>`R16Snorm` | Filter<br>Write<br>Color<br>MSAA<br>Blend | Filter<br>Write<br>Color<br>MSAA<br>Blend | All | All | All | All | All | All | All | All |
| `R16Uint`<sup>2</sup><br>`R16Sint`<sup>2</sup> | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `R16Float`<sup>2</sup> | All | All | All | All | All | All | All | All | All | All |
| `RG8Unorm` | All | All | All | All | All | All | All | All | All | All |
| `RG8Unorm_sRGB` | All | All | All | All | All | All | All | All | All | All |
| `RG8Snorm` | All | All | All | All | All | All | All | All | All | All |
| `RG8Uint`<br>`RG8Sint` | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |

## Packed 16-bit pixel formats<sup>4</sup>

Texture capabilities for packed 16-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `B5G6R5Unorm`<br>`A1BGR5Unorm`<sup>5</sup><br>`ABGR4Unorm`<sup>5</sup><br>`BGR5A1Unorm` | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse | Filter<br>Color<br>MSAA<br>Resolve<br>Blend<br>Sparse |

## Ordinary 32-bit pixel formats

Texture capabilities for ordinary 32-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `R32Uint`<sup>2</sup><br>`R32Sint`<sup>2</sup> | Write<br>Color | Write<br>Color | Write<br>Color | Write<br>Color | Atomic<br>Write<br>Color<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse |
| `R32Float`<sup>2,6</sup> | Write<br>Color<br>MSAA<br>Blend | Write<br>Color<br>MSAA<br>Blend | Write<br>Color<br>MSAA<br>Blend | Write<br>Color<br>MSAA<br>Blend | Write<br>Color<br>MSAA<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | All | All | All |
| `RG16Unorm`<br>`RG16Snorm` | Filter<br>Write<br>Color<br>MSAA<br>Blend | Filter<br>Write<br>Color<br>MSAA<br>Blend | All | All | All | All | All | All | All | All |
| `RG16Uint`<br>`RG16Sint` | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `RG16Float` | All | All | All | All | All | All | All | All | All | All |
| `RGBA8Unorm`<sup>2</sup> | All | All | All | All | All | All | All | All | All | All |
| `RGBA8Unorm_sRGB` | All | All | All | All | All | All | All | All | All | All |
| `RGBA8Snorm` | All | All | All | All | All | All | All | All | All | All |
| `RGBA8Uint`<sup>2</sup><br>`RGBA8Sint`<sup>2</sup> | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `BGRA8Unorm` | All | All | All | All | All | All | All | All | All | All |
| `BGRA8Unorm_sRGB` | All | All | All | All | All | All | All | All | All | All |

## Packed 32-bit pixel formats

Texture capabilities for packed 32-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `RGB10A2Unorm` | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | All | All | All | All | All | All | All | All | All |
| `BGR10A2Unorm` | All | All | All | All | All | All | All | All | All | All |
| `RGB10A2Uint` | Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `RG11B10Float`<sup>4</sup> | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | All | All | All | All | All | All | All | All | All |
| `RGB9E5Float`<sup>4</sup> | Filter<br>Color<br>MSAA<br>Resolve<br>Blend | All | All | All | All | All | All | All | All | All |

## Ordinary 64-bit pixel formats

Texture capabilities for ordinary 64-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `RG32Uint`<sup>7</sup><br>`RG32Sint` | Write<br>Color | Write<br>Color | Write<br>Color | Write<br>Color | Write<br>Color<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse | Atomic<br>Write<br>Color<br>MSAA<br>Sparse |
| `RG32Float`<sup>6</sup> | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | All | All | All |
| `RGBA16Unorm`<br>`RGBA16Snorm` | Filter<br>Write<br>Color<br>MSAA<br>Blend | Filter<br>Write<br>Color<br>MSAA<br>Blend | All | All | All | All | All | All | All | All |
| `RGBA16Uint`<sup>2</sup><br>`RGBA16Sint`<sup>2</sup> | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `RGBA16Float`<sup>2</sup> | All | All | All | All | All | All | All | All | All | All |

## Ordinary 128-bit pixel formats

Texture capabilities for ordinary 128-bit pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `RGBA32Uint`<sup>2</sup><br>`RGBA32Sint`<sup>2</sup> | Write<br>Color | Write<br>Color | Write<br>Color | Write<br>Color | Write<br>Color<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse | Write<br>Color<br>MSAA<br>Sparse |
| `RGBA32Float`<sup>2,6</sup> | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend | Write<br>Color<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | Write<br>Color<br>MSAA<br>Blend<br>Sparse | All | All | All |

## Compressed pixel formats<sup>4</sup>

S

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| PVRTC pixel formats<sup>8</sup> | Filter | Filter | Filter | Filter | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse |
| EAC/ETC pixel formats | Filter | Filter | Filter | Filter | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse |
| ASTC pixel formats | Filter | Filter | Filter | Filter | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse |
| HDR ASTC pixel formats | Not available | Not available | Not available | Not available | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse |
| BC pixel formats | Not available | Not available | Not available | Not available | Not available | Varies<sup>9</sup> | Varies<sup>9</sup> | Filter<br>Sparse | Filter<br>Sparse | Filter<br>Sparse |

## YUV pixel formats<sup>4</sup>

Texture capabilities for YUV pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `GBGR422`<br>`BGRG422` | Filter | Filter | Filter | Filter | Filter | Filter | Filter | Filter | Filter | Filter |

## Depth and stencil pixel formats<sup>4</sup>

Texture capabilities for depth and stencil pixel formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `Depth16Unorm` | Filter<br>MSAA | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve<br>Sparse<sup>10</sup> | Filter<br>MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse |
| `Depth32Float`<sup>6</sup> | MSAA | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve<br>Sparse<sup>10</sup> | MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse | Filter<br>MSAA<br>Resolve<br>Sparse |
| `Stencil8` | MSAA | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve<br>Sparse<sup>10</sup> | MSAA<br>Resolve<br>Sparse | MSAA<br>Resolve<br>Sparse | MSAA<br>Resolve<br>Sparse | MSAA<br>Resolve<br>Sparse |
| `Depth32Float_Stencil8` | MSAA | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | MSAA<br>Resolve | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve | Filter<br>MSAA<br>Resolve |
| `X32_Stencil8` | MSAA | MSAA | MSAA | MSAA | MSAA | MSAA | MSAA | MSAA | MSAA | MSAA |

## Extended-range and wide-color pixel formats

Texture capabilities for extended-range and wide-color formats by GPU family

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| `BGRA10_XR`<br>`BGRA10_XR_sRGB`<br>`BGR10_XR`<br>`BGR10_XR_sRGB` | Not available | All | All | All | All | All | All | All | All | All |

1. See [`MTLGPUFamily`](https://developer.apple.com/documentation/metal/mtlgpufamily) for each GPU family’s enumeration constant. All Metal 3 and Metal 4 devices support at least the texture capabilities listed in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) column.
2. Some GPUs support read/write textures where a kernel can both read from and write to a texture. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.readWriteTextureSupport`](https://developer.apple.com/documentation/metal/mtldevice/readwritetexturesupport) property at runtime.
3. The [`A8Unorm`](https://developer.apple.com/documentation/metal/mtlpixelformat/a8unorm) pixel format is incompatible with imageblocks with explicit layout. Use either an [`R8Unorm`](https://developer.apple.com/documentation/metal/mtlpixelformat/r8unorm) texture view, or imageblocks with implicit layout.
4. Formats in this group aren’t compatible with lossy texture compression through [`MTLTextureDescriptor.compressionType`](https://developer.apple.com/documentation/metal/mtltexturedescriptor).
5. Textures with the [`A1BGR5Unorm`](https://developer.apple.com/documentation/metal/mtlpixelformat/a1bgr5unorm) or [`ABGR4Unorm`](https://developer.apple.com/documentation/metal/mtlpixelformat/abgr4unorm) format are incompatible with samplers using the [`opaqueBlack`](https://developer.apple.com/documentation/metal/mtlsamplerbordercolor/opaqueblack) border color.
6. Some GPUs in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) and [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) families additionally support the Filter and Resolve texture capabilities for 32-bit floating-point pixel formats in iPadOS. You can check an individual GPU’s support for this feature by inspecting the [`MTLDevice.supports32BitFloatFiltering`](https://developer.apple.com/documentation/metal/mtldevice/3566545-supports32bitfloatfiltering) property at runtime.
7. You can only apply the [`RG32Uint`](https://developer.apple.com/documentation/metal/mtlpixelformat/rg32uint) format to a `ulong` texture on a GPU that supports the 64-bit atomics feature.
8. Only the GPUs in [`Apple3`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple3) and [`Apple4`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple4) families support [`MTLSamplerAddressMode.clampToZero`](https://developer.apple.com/documentation/metal/mtlsampleraddressmode) for the PVRTC pixel formats.
9. Some GPU devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) and [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) families support filtering and sparse BC-compressed textures in iPadOS. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsBCTextureCompression`](https://developer.apple.com/documentation/metal/mtldevice/supportsbctexturecompression) property at runtime. All [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) and [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) macOS devices have support.
10. Some GPUs in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) family in iPadOS, as well as all GPUs in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) family in macOS, support Sparse depth and stencil textures with placement heap backing. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsPlacementSparse`](https://developer.apple.com/documentation/metal/mtldevice/supportsplacementsparse) property at runtime.

---
[← GPU implementation limits by family](03-gpu-implementation-limits-by-family.md) · [↑ Contents](README.md) · [Texture buffer pixel formats →](05-texture-buffer-pixel-formats.md)
