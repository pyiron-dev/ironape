#!/usr/bin/env cwl-runner
id: get_speed
class: CommandLineTool
doc: some random docstring
inputs:
- id: input_1
  type: Any
  inputBinding:
    position: 0
- id: input_2
  type: Any
  inputBinding:
    position: 1
outputs:
- id: output_1
  type: Any
cwlVersion: v1.2
