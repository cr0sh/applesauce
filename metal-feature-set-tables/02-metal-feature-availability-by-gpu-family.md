# Metal feature availability by GPU family

| Feature<sup>1</sup> | `Metal`<br>Programming model family | `Apple`<br>Hardware family |
|---|---|---|
| MetalKit | Metal 3 & 4 | Apple2 |
| Metal performance shaders | Metal 3 & 4 | Apple2 |
| Programmable blending | Metal 3 & 4 | Apple2 |
| Separate depth and stencil attachments | Metal 3 & 4 | Apple2 |
| PVRTC pixel formats | Metal 3 & 4 | Apple2 |
| EAC/ETC pixel formats | Metal 3 & 4 | Apple2 |
| ASTC pixel formats | Metal 3 & 4 | Apple2 |
| BC pixel formats<sup>2</sup> | Metal 3 & 4 | Apple9 |
| Compressed volume texture formats | Metal 3 & 4 | Apple3 |
| Extended range pixel formats | Metal 3 & 4 | Apple3 |
| Wide color pixel format | Metal 3 & 4 | Apple2 |
| Depth-16 pixel format | Metal 3 & 4 | Apple2 |
| Linear textures | Metal 3 & 4 | Apple2 |
| MSAA depth resolve | Metal 3 & 4 | Apple3 |
| Array of textures (read) | Metal 3 & 4 | Apple3 |
| Array of textures (write) | Metal 3 & 4 | Apple6 |
| Cube map texture arrays | Metal 3 & 4 | Apple4 |
| Stencil texture views | Metal 3 & 4 | Apple2 |
| Array of samplers | Metal 3 & 4 | Apple3 |
| Sampler maximum anisotropy | Metal 3 & 4 | Apple2 |
| Sampler LOD clamp | Metal 3 & 4 | Apple2 |
| MTLSamplerState support for comparison functions | Metal 3 & 4 | Apple3 |
| 16-bit unsigned integer coordinates | Metal 3 & 4 | Apple2 |
| Border color | Metal 3 & 4 | Apple7 |
| Counting occlusion query | Metal 3 & 4 | Apple3 |
| Base vertex/instance drawing | Metal 3 & 4 | Apple3 |
| Layered rendering | Metal 3 & 4 | Apple5 |
| Layered rendering to multisample textures | Metal 3 & 4 | Apple7 |
| Memoryless render targets | Metal 3 & 4 | Apple2 |
| Dual-source blending | Metal 3 & 4 | Apple2 |
| Combined MSAA store and resolve action | Metal 3 & 4 | Apple3 |
| MSAA blits | Metal 3 & 4 | Apple2 |
| Programmable sample positions | Metal 3 & 4 | Apple2 |
| Deferred store action | Metal 3 & 4 | Apple2 |
| Memory barriers<sup>3</sup> | Metal 3 & 4 | Apple3 |
| Indirect command buffer support for memory barriers (compute) | Metal 3 & 4 | Apple3 |
| Indirect command buffer support for memory barriers (rendering) | Metal 3 & 4 | Apple9 |
| Tessellation | Metal 3 | Apple3 |
| Indirect tessellation arguments | Metal 3 | Apple5 |
| Tessellation in indirect command buffers | Metal 3 | Apple5 |
| Resource heaps | Metal 3 & 4 | Apple2 |
| Function specialization | Metal 3 & 4 | Apple2 |
| Read/write buffers in functions | Metal 3 & 4 | Apple3 |
| Read/write textures in functions | Metal 3 & 4 | Apple4 |
| Extract, insert, and reverse bits | Metal 3 & 4 | Apple2 |
| SIMD barrier | Metal 3 & 4 | Apple2 |
| Indirect draw and dispatch arguments | Metal 3 & 4 | Apple3 |
| Argument buffers tier 1 | Metal 3 & 4 | Apple2 |
| Argument buffers tier 2 | Metal 3 & 4 | Apple6 |
| Indirect command buffers (rendering) | Metal 3 & 4 | Apple3 |
| Indirect command buffers (compute) | Metal 3 & 4 | Apple3 |
| Uniform type | Metal 3 & 4 | Apple2 |
| Imageblocks | Metal 3 & 4 | Apple4 |
| Tile shaders | Metal 3 & 4 | Apple4 |
| Imageblock sample coverage control | Metal 3 & 4 | Apple4 |
| Post-depth coverage | Metal 3 & 4 | Apple4 |
| Quad-scoped permute operations | Metal 3 & 4 | Apple4 |
| Quad-scoped ballot operation | Metal 3 & 4 | Apple6 |
| Quad-scoped reduction operations | Metal 3 & 4 | Apple7 |
| SIMD-scoped permute operations | Metal 3 & 4 | Apple6 |
| SIMD-scoped reduction operations | Metal 3 & 4 | Apple7 |
| SIMD-scoped matrix multiply operations | Metal 3 & 4 | Apple7 |
| Raster order groups | Metal 3 & 4 | Apple4 |
| Nonuniform threadgroup size | Metal 3 & 4 | Apple4 |
| Multiple viewports | Metal 3 & 4 | Apple5 |
| Stencil feedback | Metal 3 & 4 | Apple5 |
| Stencil resolve | Metal 3 & 4 | Apple5 |
| Nonsquare tile dispatch | Metal 3 & 4 | Apple5 |
| Texture swizzle | Metal 3 & 4 | Apple2 |
| Placement heap | Metal 3 & 4 | Apple2 |
| Primitive ID | Metal 3 & 4 | Apple7 |
| Barycentric coordinates | Metal 3 & 4 | Apple7 |
| Read/write cube map textures in functions | Metal 3 & 4 | Apple4 |
| Sparse textures<sup>4</sup> | Metal 3 & 4 | Apple6 |
| Sparse depth and stencil textures<sup>5</sup> | Metal 3 & 4 | Apple8 |
| Variable rasterization rate | Metal 3 & 4 | Apple6 |
| Vertex amplification | Metal 3 & 4 | Apple6 |
| 64-bit integer math | Metal 3 & 4 | Apple3 |
| Lossy texture compression | Metal 3 & 4 | Apple8 |
| SIMD shift and fill | Metal 3 & 4 | Apple8 |
| Render dynamic libraries | Metal 3 & 4 | Apple6 |
| Compute dynamic libraries | Metal 3 & 4 | Apple6 |
| Mesh shading | Metal 3 & 4 | Apple7 |
| Indirect mesh draw arguments | Metal 3 & 4 | Apple9 |
| Indirect command buffers containing mesh draws | Metal 3 & 4 | Apple9 |
| MetalFX spatial upscaling | Metal 3 & 4 | Apple3 |
| MetalFX temporal upscaling | Metal 3 & 4 | Apple7 |
| MetalFX frame interpolation | Metal 3 & 4 | Apple5 |
| MetalFX denoised upscaling | Metal 3 & 4 | Apple9 |
| Fast resource loading | Metal 3 & 4 | Apple2 |
| Ray tracing in compute pipelines | Metal 3 & 4 | Apple6 |
| Ray tracing in render pipelines<sup>6</sup> | Metal 3 & 4 | Apple6 |
| Floating-point atomics | Metal 3 & 4 | Apple7 |
| Texture atomics | Metal 3 & 4 | Apple6 |
| 64-bit atomics<sup>7</sup> | Metal 3 & 4 | Apple9 |
| Query texture LOD<sup>8</sup> | Metal 3 & 4 | Apple8 |
| Binary archives | Metal 3 & 4 | Apple3 |
| Function pointers in compute pipelines | Metal 3 & 4 | Apple6 |
| Function pointers in render pipelines<sup>6</sup> | Metal 3 & 4 | Apple6 |
| Depth sample compare bias and gradient | Metal 3 & 4 | Apple2 |
| Nonprivate depth stencil textures | Metal 3 & 4 | Apple2 |
| Dynamic stride for attribute buffers | Metal 3 & 4 | Apple4 |
| [`MTLAttributeFormat.floatRGB9E5`](https://developer.apple.com/documentation/metal/mtlattributeformat) and [`.floatRG11B10`](https://developer.apple.com/documentation/metal/mtlattributeformat/floatrg11b10) | Metal 3 & 4 | Apple5 |
| [`MTLDataType.bfloat`](https://developer.apple.com/documentation/metal/mtldatatype) (brain float) scalar and vector cases | Metal 3 & 4 | Apple6 |
| Relaxed math | Metal 3 & 4 | Apple4 |
| Global built-ins and bindings | Metal 3 & 4 | Apple6 |
| Memory coherence for textures and buffers in shaders | Metal 3 & 4 | Apple6 |
| Per-pipeline shader validation | Metal 3 & 4 | Apple6 |
| Shader logging | Metal 3 & 4 | Apple6 |
| Residency sets | Metal 3 & 4 | Apple6 |
| Acceleration structures containing row-major matrices | Metal 3 & 4 | Apple9 |
| Ray tracing with per-component motion interpolation | Metal 3 & 4 | Apple9 |
| Direct access to on-chip ray-intersection result storage | Metal 3 & 4 | Apple9 |
| Fragment visibility count accumulation | Metal 3 & 4 | Apple7 |
| [Argument tables](https://developer.apple.com/documentation/metal/mtl4argumenttable) | Metal 4 | Apple7 |
| [Command allocators](https://developer.apple.com/documentation/metal/mtl4commandallocator) | Metal 4 | Apple7 |
| [Decoupled command queues and command buffers](https://developer.apple.com/documentation/metal/mtl4commandqueue) | Metal 4 | Apple7 |
| [Texture view pools](https://developer.apple.com/documentation/metal/mtltextureviewpool) | Metal 3 & 4 | Apple7 |
| [Command barriers](https://developer.apple.com/documentation/metal/resource-synchronization) | Metal 4 | Apple7 |
| Placement sparse buffers<sup>9</sup> | Metal 4 | Apple8 |
| Placement sparse textures<sup>9</sup> | Metal 4 | Apple8 |
| [Dedicated compilation contexts](https://developer.apple.com/documentation/metal/mtl4compiler) | Metal 4 | Apple7 |
| [Pipeline dataset serialization](https://developer.apple.com/documentation/metal/mtl4pipelinedatasetserializer) | Metal 4 | Apple7 |
| Flexible render pipeline state | Metal 4 | Apple7 |
| Color attachment mapping | Metal 3 & 4 | Apple7 |
| [Machine learning encoding](https://developer.apple.com/documentation/metal/mtl4machinelearningcommandencoder) | Metal 4 | Apple7 |
| [Tensors](https://developer.apple.com/documentation/metal/MTLTensor) | Metal 4 | Apple7 |
| [Performance counter heaps](https://developer.apple.com/documentation/metal/mtl4counterheap) | Metal 4 | Apple7 |
| [Address-driven acceleration structure builds](https://developer.apple.com/documentation/metal/mtl4computecommandencoder) | Metal 4 | Apple9 |
| [Acceleration structure build options](https://developer.apple.com/documentation/metal/mtlaccelerationstructureusage) | Metal 3 & 4 | Apple9 |
| Intersection function buffers | Metal 3 & 4 | Apple9 |
| [Sampler minimum and maximum reduction](https://developer.apple.com/documentation/metal/mtlsamplerreductionmode) | Metal 3 & 4 | Apple10 |
| [Sampler LOD bias](https://developer.apple.com/documentation/metal/mtlsamplerdescriptor/lodbias) | Metal 3 & 4 | Apple10 |
| Access to pre-raster per-vertex values | Metal 3 & 4 | Apple10 |
| [Depth bounds testing](https://developer.apple.com/documentation/metal/mtlrendercommandencoder/setdepthtestbounds%28_:%29) | Metal 3 & 4 | Apple10 |
| Indirect command buffer support for raster and depth/stencil state | Metal 3 & 4 | Apple10 |
| Atomics on cube map and cube map array textures | Metal 3 & 4 | Apple10 |
| Universal texture compression | Metal 3 & 4 | Apple10 |
| Acquire and release memory ordering atomics | Metal 3 & 4 | Apple7 |
| 2 x 1 and 1 x 2 block texture reads | Metal 3 & 4 | Apple7 |
| Clamp to edge behavior for texture reads | Metal 3 & 4 | Apple7 |
| Integer coordinate offsets for texture reads and atomics | Metal 3 & 4 | Apple7 |
| [Generic address space](https://developer.apple.com/documentation/metal/writing-reusable-gpu-functions-with-generic-pointers) | Metal 3 & 4 | Apple7 |
| [RGB pixel formats](https://developer.apple.com/documentation/metal/mtlpixelformat)<sup>10</sup> | Metal 3 & 4 | Apple11 |
| Compute shader forward progress guarantees | Metal 3 & 4 | Apple11 |
| Vertex attribute interpolation preserves INF/NAN | Metal 3 & 4 | Apple11 |
| FP32 denormalized numbers | Metal 3 & 4 | Apple11 |

1. This table identifies feature availability across the Metal 3 and Metal 4 programming models. The Metal 3 programming model is the combined Metal 1, 2, and 3 API surface and is available on all Apple GPU families; the Metal 4 programming model is available as of [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7). A feature is available when the programming model you are targeting appears in its Metal column, starting with GPU devices in the hardware family listed in its Apple column. See [`MTLGPUFamily`](https://developer.apple.com/documentation/metal/mtlgpufamily) for each GPU family’s enumeration constant.
2. Some GPU devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) and [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) families support BC texture compression in iPadOS. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsBCTextureCompression`](https://developer.apple.com/documentation/metal/mtldevice/supportsbctexturecompression) property at runtime. As of [`Apple9`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple9) all GPUs have support.
3. GPU devices in [`Apple3`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple3) through [`Apple11`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple11) families don’t support memory barriers that include the [`MTLRenderStages.fragment`](https://developer.apple.com/documentation/metal/mtlrenderstages) or [`.tile`](https://developer.apple.com/documentation/metal/mtlrenderstages/tile) stages in the `after` argument, or [`MTLBarrierScope.renderTargets`](https://developer.apple.com/documentation/metal/mtlbarrierscope) in the `scope` argument of [`MTLRenderCommandEncoder.memoryBarrier(scope:after:before:)`](https://developer.apple.com/documentation/metal/mtlrendercommandencoder/memorybarrier%28scope:after:before:%29) and [`MTLRenderCommandEncoder.memoryBarrier(resources:after:before:)`](https://developer.apple.com/documentation/metal/mtlrendercommandencoder/memorybarrier%28resources:after:before:%29).
4. GPU devices starting with the [`Apple6`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple6) family support sparse color textures with automatic heap backing. Automatic heap backing doesn’t support sparse buffers or sparse textures with [`1D`](https://developer.apple.com/documentation/metal/mtltexturetype/type1d), [`1DArray`](https://developer.apple.com/documentation/metal/mtltexturetype/type1darray), or [`TextureBuffer`](https://developer.apple.com/documentation/metal/mtltexturetype/typetexturebuffer) texture types.
5. Some GPU devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) family, including all [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) macOS devices, support sparse depth and stencil textures with placement heap backing. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsPlacementSparse`](https://developer.apple.com/documentation/metal/mtldevice/supportsplacementsparse) property at runtime. As of [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8), all GPUs have support for both placement and automatic heap backing for sparse color, depth, and stencil textures.
6. Support for function pointers and ray tracing in render pipelines isn’t compatible with mesh shading. You can only use Metal IR linking through [`MTLLinkedFunctions.privateFunctions`](https://developer.apple.com/documentation/metal/mtllinkedfunctions/) in render pipelines using mesh shading.
7. GPU devices in the [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) family support 64-bit atomic minimum and maximum using `ulong`, on both buffers and textures, only on macOS. The full set of 64-bit atomic operations is supported on all platforms starting with [`Apple9`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple9).
8. Some GPU devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) family support query texture LOD. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsQueryTextureLOD`](https://developer.apple.com/documentation/metal/mtldevice/supportsquerytexturelod) property at runtime. As of [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) all GPUs have support.
9. Some GPU devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) family, including all [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) macOS devices, support sparse buffers and textures with placement heap backing. You can check an individual GPU’s support for this feature by inspecting its [`MTLDevice.supportsPlacementSparse`](https://developer.apple.com/documentation/metal/mtldevice/supportsplacementsparse) property at runtime. As of [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) all GPUs have support.
10. You can use RGB pixel formats only with textures you create from an [`MTLTextureDescriptor`](https://developer.apple.com/documentation/metal/mtltexturedescriptor) when its [`textureType`](https://developer.apple.com/documentation/metal/mtltexturedescriptor/texturetype) property is equal to [`MTLTextureType.typeTextureBuffer`](https://developer.apple.com/documentation/metal/mtltexturetype/typetexturebuffer) and its [`usage`](https://developer.apple.com/documentation/metal/mtltexturedescriptor/usage) property doesn't include the [`MTLTextureUsage.shaderWrite`](https://developer.apple.com/documentation/metal/mtltextureusage) option.

---
[← Metal GPUs](01-metal-gpus.md) · [↑ Contents](README.md) · [GPU implementation limits by family →](03-gpu-implementation-limits-by-family.md)
