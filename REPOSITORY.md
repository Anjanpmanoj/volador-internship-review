# Repository Map and Technical Review

**Volador Aerospace | Task 09 | Anjan P Manoj | 11 December 2026**

## 1. Objective

Present the repository map, setup notes and open questions to the mentor. Review existing tests, logging, error handling and setup documentation. The first two weeks focus on learning and review.

## 2. Repository map

The personal internship submission repository is separate from the original WarCase workspace. Its simplified documentation layout is:

```text
volador-internship-review/
├── README.md
├── REPOSITORY.md
├── .gitignore
├── reports/
├── inference_engine/
│   └── README.md
└── gazebo/
    └── README.md
```

`reports/` contains the task reports. `inference_engine/` and `gazebo/` contain the respective learning-example setup notes. Independent example assets may be added after checking sharing permissions. This map describes the simplified documentation layout, not the entire upstream project.

The personal repository does not have an `INSTALL_AND_RUN.md`, `config/`, `launch/` or a ROS package source tree. The earlier repository-map assignment covered the original upstream workspace, which is a separate project.

The first commit and push of the personal documentation repository were successful according to the supplied Git terminal log. The updated structure has not yet been pushed at the time of writing.

## 3. Environment and setup notes

| Component | Recorded environment |
| --- | --- |
| Windows shell | PowerShell 5.1 |
| Python | Python 3.11.0 in an isolated virtual environment |
| Linux | Ubuntu 22.04 under WSL2 |
| Cloud experiments | Google Colab, Tesla T4 GPU |
| Independent inference | ONNX Runtime, NumPy and Pillow |
| Simulation | Gazebo Fortress 6.18.0 |
| ROS | ROS 2 Humble (reported installed) |
| Version control | Git, main branch of personal review repository |

The earlier Windows setup exposed a Python interpreter mismatch: the system command selected Python 3.7, whereas the virtual environment used Python 3.11. PowerShell activation resolved that mismatch. The Gazebo GUI also exhibited a blank window and a Qt/OpenGL crash. The built-in shapes example subsequently rendered using the corrected graphics settings. The setup notes in the two subdirectories describe the independent exercises.

## 4. Test review

| Area | Recorded outcome |
| --- | --- |
| Numerical ONNX exercise | 8 of 8 software checks passed in the recorded run. |
| Independent tabletop exercise | 8 of 8 software checks passed, including static-image inference and failure cases. |
| Evaluation review | Train/validation/test roles, precision, recall, mAP and confusion matrices documented in Task 08. |
| Upstream repository tests | Existing tests were discussed in the repository review material; no personal full-suite execution result is claimed. |
| Simulator familiarization | Built-in shapes GUI rendered; this is not detector validation. |

The two software test totals refer to separate educational exercises. They are not accuracy percentages. Evaluation CSV files and plots are results, rather than automated test source files. The colleague review documents are reference material, not evidence of tests personally performed.

## 5. Logging and error handling

The independent Python exercise recorded execution time, software versions, model-loading status, input/output metadata, per-image results and exception names. The recorded failure-path checks included:

| Condition | Observed behavior in independent example |
| --- | --- |
| Missing model | File-load error |
| Invalid model | Parsing error |
| Wrong tensor shape or data type | Runtime rejection |
| Missing or invalid image | File or image-reading exception |
| Valid image | Output generated and saved |

The original source repository and supplied colleague reviews describe additional logging and test resources, but this submission does not assert that those facilities were verified end to end. No upstream implementation changes are claimed in this checkpoint.

## 6. Setup documentation review

The personal repository uses its root README and two short subdirectory guides. The upstream installation guide discussed in the earlier repository review is not a file in this personal submission. Setup documentation should distinguish observed versions from requirements, identify the correct shell and environment, and avoid claiming unperformed tests. Dataset independence has not been established by a recorded duplicate check.

## 7. Open questions for the mentor

1. Which repository snapshot and branch should be used as the reference for future tasks?
2. Which reports, screenshots and independent examples are approved for sharing, and where should company-specific artifacts be stored?
3. Which tests are approved for execution during the learning phase, and what evidence is expected?
4. Is there a project-wide convention for logging, error reporting and documentation?
5. Which environment and dependency versions should be treated as the approved reference?
6. What scope and approval process apply to work after the first two weeks?

## 8. Conclusion

The first two weeks covered software familiarization, environment setup, Git, preprocessing, model-interface concepts, evaluation and documentation. The review consolidates the available evidence and distinguishes observed outcomes from unverified system behavior.

Reference material: the supplied Task 03, Task 07 and Task 08 reports; the original Task 09 review; the PowerShell repository listing and Git push log; and the independent tabletop execution record.
