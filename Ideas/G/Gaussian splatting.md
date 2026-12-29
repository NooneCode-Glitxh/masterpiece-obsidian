---
type: idea
words: 1037
sources: 9
source: "https://en.wikipedia.org/w/index.php?oldid=1393660023"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-28
made: build.py
aliases:
  - "Gaussian splatting"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/89/Gaussian_Splat_Video.webm/500px-Gaussian_Splat_Video.webm.jpg"
---

# Gaussian splatting

![Gaussian splatting|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/89/Gaussian_Splat_Video.webm/500px-Gaussian_Splat_Video.webm.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gaussian_Splat_Video.webm)*

**Gaussian splatting** is a [[Volume rendering|volume rendering]] technique that deals with the direct rendering of volume data without converting the data into surface or line primitives. The technique was originally introduced as splatting by Lee Westover in the early 1990s.

This technique was revitalized and exploded in popularity in 2023, when Bernhard Kerbl and Georgios Kopanas at Inria proposed the seminal **3D Gaussian splatting** that offers real-time radiance field rendering. Like other radiance field methods, it can convert multiple images into a representation of 3D space, then use the representation to create images as seen from new angles. Multiple works soon followed, such as 3D temporal Gaussian splatting that offers real-time dynamic scene rendering.

## 3D Gaussian splatting

**3D Gaussian splatting** (**3DGS**) is a rasterization-based technique used in the field of real-time radiance fields for representing and rendering photorealistic three-dimensional scenes from a sparse set of two-dimensional images. It enables the creation of high-quality real-time novel-view scenes by combining multiple photos or videos, addressing a significant challenge in the field.

The method represents scenes with 3D Gaussians that retain properties of continuous volumetric radiance fields, integrating sparse points produced during camera calibration. It introduces an anisotropic representation using 3D Gaussians to model radiance fields, along with an interleaved optimization and density control of the Gaussians. A fast visibility-aware rendering algorithm supporting anisotropic splatting is also proposed, catering to GPU usage.

### Method

#### Data collection

Similarly to neural radiance fields, 3DGS requires standard 2D images. Prior to training, the position and orientation of each image must be reconstructed via Structure from Motion (SfM). SfM additionally provides the underlying sparse point cloud necessary for 3DGS initialization.

#### Training

The method involves several key steps:

- Input: A set of images of a static scene along with camera positions, expressed as a sparse point cloud.
- 3D Gaussians: Definition of mean, covariance matrix, and opacity for each Gaussian.
- Color representation: Using spherical harmonics to model view-dependent appearance.
- Optimization algorithm: Optimizing the parameters using stochastic gradient descent to minimize a loss function combining L1 loss and D-SSIM, inspired by the Plenoxels work.
- Rasterizer: Implementing a tile-based rasterizer for fast sorting and backward pass, enabling efficient blending of Gaussian components.

The method uses differentiable 3D Gaussian splatting, which is unstructured and explicit, allowing rapid rendering and projection to 2D splats. The covariance of the Gaussians can be thought of as configurations of an ellipsoid, which can be mathematically decomposed into a scaling matrix and a rotation matrix. The gradients for all parameters are derived explicitly to overcome any overhead due to autodiff.

Each step of rendering is followed by a comparison to the training views available in the dataset. The optimization uses the difference to create a dense set of 3D Gaussians that represent the scene as accurately as possible.

#### Using

An optimized set of 3D Gaussians is saved onto the computer. Like in the training step, a renderer creates a view from these Gaussians.

Several sets of Gaussians can be composed together into larger scenes.

### Results and evaluation

The authors tested their algorithm on 13 real scenes from previously published datasets and the synthetic Blender dataset. They compared their method against state-of-the-art techniques like Mip-NeRF360, InstantNGP, and Plenoxels. Quantitative evaluation metrics used were PSNR, L-PIPS, and SSIM.

Their fully converged model (30,000 iterations) achieves quality on par with or slightly better than Mip-NeRF360, but with significantly reduced training time (35–45 minutes vs. 48 hours) and faster rendering (real-time vs. 10 seconds per frame). At 7,000 iterations (5–10 minutes of training), their method achieves comparable quality to InstantNGP and Plenoxels.

For synthetic bounded scenes (Blender dataset), they achieved state-of-the-art results even with random initialization, starting from 100,000 uniformly random Gaussians.

### Limitations

Some limitations of the method include:

- Elongated artifacts or "splotchy" Gaussians in some areas.
- Occasional popping artifacts due to large Gaussians created by the optimization, especially in regions with view-dependent appearance.
- Higher memory consumption compared to Neural Radiance Field (NeRF) based solutions, though still more compact than previous point-based approaches.
- May require hyperparameter tuning (e.g., reducing position learning rate) for very large scenes.
- Peak GPU memory consumption during training can be high (over 20 GB) in the current unoptimized prototype.

The authors note that some of these limitations could potentially be addressed through future improvements like better culling approaches, antialiasing, regularization, and compression techniques.

## 3D temporal Gaussian splatting

Extending 3D Gaussian splatting to dynamic scenes, **3D temporal Gaussian splatting** incorporates a time component, allowing for real-time rendering of dynamic scenes with high resolutions. It represents and renders dynamic scenes by modeling complex motions while maintaining efficiency. The method uses a HexPlane to connect adjacent Gaussians, providing an accurate representation of position and shape deformations. By utilizing only a single set of canonical 3D Gaussians and predictive analytics, it models how they move over different timestamps.

It is sometimes referred to as "4D Gaussian splatting"; however, this naming convention implies the use of 4D Gaussian primitives (parameterized by a 4×4 mean and a 4×4 covariance matrix). Most work in this area still employs 3D Gaussian primitives, applying temporal constraints as an extra parameter of optimization.

Achievements of this technique include real-time rendering on dynamic scenes with high resolutions, while maintaining quality. It showcases potential applications for future developments in film and other media, although there are current limitations regarding the length of motion captured.

## Applications

3D Gaussian splatting has been adapted and extended across various computer vision and graphics applications, from dynamic scene rendering to autonomous driving simulations and 4D content creation:

- Text-to-3D using Gaussian Splatting: Applies 3D Gaussian splatting to text-to-3D generation.
- End-to-end Autonomous Driving: Mentions 3D Gaussian splatting as a data-driven sensor simulation method for autonomous driving, highlighting its ability to generate realistic novel views of a scene.
- SuGaR: Proposes a method to extract precise and fast meshes from 3D Gaussian splatting.
- SplaTAM: Applies 3D Gaussian-based radiance fields to Simultaneous Localization and Mapping (SLAM), leveraging fast rendering and optimization capabilities to achieve state-of-the-art results.
- Align Your Gaussians: Uses dynamic 3D Gaussians for 4D content creation from text.

## See also

- Ambisonics
- Computer graphics
- Neural radiance field
- [[Volume rendering]]

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- SPLATTING: A Parallel, Feed-Forward Volume Rendering Algorithm: <https://articles.tomasparks.name/publications/Westover1991.pdf>
- Splatting: <http://web.eecs.utk.edu/~huangj/CS594S02/splatting.ppt>
- SPLATTING: A Parallel, Feed-Forward Volume Rendering Algorithm: <https://www.cs.unc.edu/techreports/91-029.pdf>
- 3D Gaussian Splatting - Paper Explained, Training NeRFStudio: <https://learnopencv.com/3d-gaussian-splatting/>
- 3D Gaussian Splatting for Real-Time Radiance Field Rendering: <https://dl.acm.org/doi/10.1145/3592433>
- Computer Vision – ECCV 2020, Springer International Publishing: <http://dx.doi.org/10.1007/978-3-030-58452-8_24>
- Instant neural graphics primitives with a multiresolution hash encoding: <http://dx.doi.org/10.1145/3528223.3530127>
- Actors worst fears come true? New 3D Temporal Gaussian Splatting method captures human motion, VentureBeat: <https://venturebeat.com/ai/actors-worst-fears-come-true-new-4d-gaussian-splatting-method-captures-human-motion>
- End-to-end Autonomous Driving: Challenges and Frontiers: <http://dx.doi.org/10.1109/tpami.2024.3435937>

---
Text from Wikipedia, "Gaussian splatting", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1393660023), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
