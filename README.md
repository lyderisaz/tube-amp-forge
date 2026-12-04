# Tube Amp Forge

Engineering repository for a two-channel high-fidelity vacuum-tube preamplifier.

**Project language:** English  
**Design authority:** approved requirements and decisions recorded in this repository  
**Current phase:** G2 phono engineering (G1 passed; G2 open)  
**Safety classification:** hazardous mains and high-voltage equipment; not a beginner construction project

## Start here

1. [Document index v0.1](docs/INDEX_v0.1.md): every current document, grouped by gate. Start here for navigation.
2. [Project status](project/STATUS.md) and [decision register](project/DECISIONS.md): what is approved, what is open.
3. [Requirements baseline](docs/FINAL_REQUIREMENTS.md) and [engineering rules](docs/ENGINEERING_RULES.md).
4. [Architecture and staged workflow](docs/ARCHITECTURE_AND_WORKFLOW.md).
5. [Research notes and source register](docs/RESEARCH_NOTES.md).
6. Superseded document revisions are kept for traceability in [docs/archive/](docs/archive/).

## Repository principles

- Preserve original intent; do not silently promote proposals into approved requirements.
- No simulated, measured, reviewed, backed-up, or committed result may be claimed unless it actually exists and is verifiable.
- Every design decision must have a rationale, alternatives, evidence, status, and approval record.
- Safety, traceability, and reproducibility take precedence over schedule and convenience.
- GitHub is the authoritative remote version history. It is not automatically a second independent physical backup.

## Status

See [project/STATUS.md](project/STATUS.md) for the current gate state. Nothing in this repository is a completed circuit design, simulation result, safety assessment, or hardware build unless the status file says so.

66. [ECC83S line-stage 5 V RMS internal-swing screen](docs/G1_ECC83S_LINE_STAGE_5V_INTERNAL_SWING_SCREEN_REV0_1.md)

67. [ECC83S integrated source, tone-extrema and headroom screen](docs/G1_ECC83S_LINE_STAGE_GAIN_AND_TONE_EXTREMA_SCREEN_REV0_1.md)

68. [G5 heater budget by XLR output architecture](docs/G5_HEATER_SUPPLY_ANALYSIS.md)

69. [ECC83S source/tone-extrema calculation script](analysis/line_stage/ecc83_source_tone_extrema_screen.py)

70. [XLR conservative output-impedance design target screen](docs/G1_XLR_OUTPUT_IMPEDANCE_CONSERVATIVE_TARGET_SCREEN_REV0_1.md)

71. [RCA ECC99 cathode-follower output-stage screen](docs/G4_RCA_ECC99_CATHODE_FOLLOWER_SCREEN_REV0_1.md)
72. [ECC99 RCA output-stage calculation script](analysis/rca/ecc99_cathode_follower_screen.py)

73. [RCA ECC99 parallel-section cathode-follower screen](docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md)
74. [ECC99 parallel-section RCA calculation script](analysis/rca/ecc99_parallel_cathode_follower_screen.py)

75. [Updated candidate tube complement and power envelope](docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md)
76. [Updated G1 integrated power reconciliation](docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md)
77. [G5 rectifier current envelope update](docs/G5_B_PLUS_RECTIFIER_COMPARISON.md)

78. [Updated G1 system architecture after output-stage decisions](docs/G1_SYSTEM_ARCHITECTURE.md)

79. [ECC83S two-stage global-feedback line-stage candidate report](docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md)
80. [Reproducible ECC83S global-feedback line-stage calculation script](analysis/line_stage/ecc83_global_feedback_line_stage_screen.py)
81. [D-026 ECC83S small-signal MNA AC and stability report](docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md)
82. [Reproducible D-026 ECC83S AC MNA calculation script](analysis/line_stage/ecc83_global_feedback_ac_mna.py)

83. [G1 architecture decision package](docs/G1_ARCHITECTURE_DECISION_PACKAGE.md)

84. [G2 LL1941 loaded MC SUT gain/loading/noise screen](docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md)
85. [Reproducible LL1941 loaded MC SUT calculation](analysis/phono/ll1941_loaded_screen.py)
86. [G2 direct active MC input-noise budget](docs/G2_ACTIVE_MC_NOISE_BUDGET_SCREEN_REV0_1.md)
87. [Reproducible active MC noise-budget calculation](analysis/phono/active_mc_noise_budget.py)


88. [G2 Ortofon 2M Red MM cartridge loading response screen](docs/G2_MM_CARTRIDGE_LOADING_RESPONSE_REV0_1.md)
89. [Reproducible MM cartridge R-L-C loading calculation](analysis/phono/mm_cartridge_loading_response.py)

90. [G2 MM input passive-network thermal-noise screen](docs/G2_MM_INPUT_THERMAL_NOISE_REV0_1.md)
91. [Reproducible MM input thermal-noise calculation](analysis/phono/mm_input_thermal_noise.py)

92. [G2 E88CC MM input-triode quasi-static headroom screen](docs/G2_E88CC_MM_INPUT_QUASISTATIC_SCREEN_REV0_1.md)
93. [Reproducible E88CC MM input headroom calculation](analysis/phono/e88cc_mm_input_quasistatic.py)

94. [G2 E88CC MM input and RIAA-driver headroom screen](docs/G2_E88CC_MM_TWO_STAGE_HEADROOM_REV0_1.md)
95. [Reproducible E88CC two-stage headroom calculation](analysis/phono/e88cc_mm_two_stage_headroom.py)

96. [G2 integrated MM phono four-triode 1 kHz screen](docs/G2_MM_FULL_CHAIN_1KHZ_SCREEN_REV0_1.md)
97. [Reproducible integrated MM phono chain calculation](analysis/phono/mm_full_chain_1khz_screen.py)

98. [G2 integrated MM phono full-chain AC response screen](docs/G2_MM_FULL_CHAIN_AC_RESPONSE_REV0_1.md)
99. [Reproducible integrated MM AC response calculation](analysis/phono/mm_full_chain_ac_response.py)

100. [G2 RIAA-weighted MM input passive-network noise screen](docs/G2_MM_INPUT_RIAA_WEIGHTED_NOISE_REV0_1.md)
101. [Reproducible RIAA-weighted MM input noise calculation](analysis/phono/mm_input_riaa_weighted_noise.py)

102. [G2 passive N1 RIAA network resistor-noise screen](docs/G2_MM_RIAA_NETWORK_NOISE_REV0_1.md)
103. [Reproducible N1 RIAA resistor-noise calculation](analysis/phono/mm_riaa_network_noise.py)

104. [G2 MM triode noise evidence and model limits](docs/G2_MM_TUBE_NOISE_EVIDENCE_SCREEN_REV0_1.md)
105. [G2 MM triode white-noise baseline](docs/G2_MM_TRIODE_WHITE_NOISE_BASELINE_REV0_1.md)
106. [Reproducible MM triode white-noise baseline calculation](analysis/phono/mm_triode_white_noise_baseline.py)

107. [G2 Blencowe empirical MM tube-noise screen](docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md)
108. [Reproducible Blencowe MM tube-noise calculation](analysis/phono/mm_blencowe_noise_screen.py)

109. [G2 MM integrated partial noise budget](docs/G2_MM_INTEGRATED_PARTIAL_NOISE_BUDGET_REV0_1.md)
110. [Reproducible MM integrated partial noise budget calculation](analysis/phono/mm_integrated_partial_noise_budget.py)

111. [G2 LL1941 SUT-fed MC integrated partial noise screen](docs/G2_MC_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md)
112. [Reproducible LL1941 SUT integrated partial noise calculation](analysis/phono/sut_integrated_partial_noise.py)

113. [G2 JJ E88CC Koren typical-point mismatch](docs/G2_E88CC_KOREN_TYPICAL_POINT_MISMATCH_REV0_1.md)

114. [G2 active MC E88CC input-noise feasibility screen](docs/G2_ACTIVE_MC_E88CC_INPUT_NOISE_FEASIBILITY_REV0_1.md)

115. [G2 PHONO B+ branch RC isolation screen](docs/G2_PHONO_BPLUS_BRANCH_RC_SCREEN_REV0_1.md)

116. [G2 MM stage resistor thermal-noise follow-on](docs/G2_MM_STAGE_RESISTOR_NOISE_FOLLOWON_REV0_1.md)
117. [Reproducible MM stage resistor thermal-noise calculation](analysis/phono/mm_stage_resistor_noise.py)

118. [G2 PHONO noise compatibility screen against PERF-006](docs/G2_PHONO_NOISE_VS_PERF006_SCREEN_REV0_1.md)

119. [G2 MM follower grid-reference resistor noise follow-on](docs/G2_MM_GRID_REFERENCE_NOISE_FOLLOWON_REV0_1.md)
120. [Reproducible MM follower grid-reference resistor noise calculation](analysis/phono/mm_grid_reference_noise.py)

121. [G2 PHONO +80 V grid-reference supply sensitivity](docs/G2_PHONO_80V_GRID_REFERENCE_SUPPLY_SCREEN_REV0_1.md)

122. [G2 LL1941 MC input overload screen](docs/G2_LL1941_MC_INPUT_OVERLOAD_SCREEN_REV0_1.md)

123. [G2 MM/MC final follower headroom reassessment](docs/G2_MM_FINAL_FOLLOWER_HEADROOM_FAILURE_SCREEN_REV0_1.md)

124. [G2 exploratory ECC99 parallel phono final-follower screen](docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_CANDIDATE_SCREEN_REV0_1.md)
125. [Reproducible exploratory ECC99 phono follower calculation](analysis/phono/ecc99_parallel_phono_follower_screen.py)

126. [G2 ECC99 curve digitization and Koren validation protocol](docs/G2_ECC99_CURVE_DIGITIZATION_AND_KOREN_VALIDATION_PROTOCOL_REV0_1.md)
127. [Reproducible ECC99 Koren curve fitting utility](analysis/phono/fit_ecc99_koren_from_digitized_curves.py)

128. [G2 ECC99 PHONO follower B+ and heater impact](docs/archive/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_1.md)

129. [G2 ECC99 phono follower bias sweep](docs/G2_ECC99_PARALLEL_PHONO_FOLLOWER_BIAS_SWEEP_REV0_1.md)

130. [G2 ECC99 PHONO follower B+ and heater impact, rev 0.2](docs/G2_ECC99_PHONO_FOLLOWER_POWER_IMPACT_REV0_2.md)

131. [G2 1 kHz full-chain headroom with ECC99 Q4](docs/G2_ECC99_PHONO_FULL_CHAIN_1KHZ_HEADROOM_SCREEN_REV0_1.md)

132. [G2 E88CC Q2 RIAA-follower bias sensitivity](docs/G2_E88CC_Q2_FOLLOWER_BIAS_SENSITIVITY_REV0_1.md)

133. [G2 ECC99 manufacturer-capacitance / Koren-subcircuit audit](docs/G2_ECC99_MANUFACTURER_CAPACITANCE_MODEL_AUDIT_REV0_1.md)

134. [Reproducible ECC99 capacitance-model audit calculation](analysis/phono/ecc99_capacitance_model_audit.py)

135. [JJ ECC99 typical-capacitance LTspice wrappers](simulation/models/JJ_ECC99_JJ_TYPICAL_CAPS.lib)

136. [G2 ECC99 Q3 loading and full-chain gain correction](docs/G2_ECC99_Q3_LOAD_AND_FULL_CHAIN_GAIN_CORRECTION_REV0_1.md)
137. [Reproducible ECC99 Q3 loading / grid-return sweep](analysis/phono/ecc99_q3_loading_full_chain_correction.py)


138. [G2 conditional constant-velocity low-frequency overload screen](docs/G2_MM_CONSTANT_VELOCITY_LOW_FREQUENCY_OVERLOAD_SCREEN_REV0_1.md)
139. [Reproducible conditional low-frequency overload calculation](analysis/phono/mm_constant_velocity_low_frequency_screen.py)
140. [G2 A-weighted shorted-input phono noise calculation](analysis/phono/mm_phono_noise_vs_perf006.py)
141. [LL1941 1:16 magnetizing-inductance sensitivity](analysis/phono/ll1941_magnetizing_inductance_sensitivity.py)

142. [G2 LL1941 loaded magnetizing-inductance requirement envelope](docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md)
143. [Reproducible LL1941 loaded magnetizing-inductance requirement calculation](analysis/phono/ll1941_loaded_lm_requirement.py)

144. [G2 LL1941 PH-003 load resistor tolerance screen](docs/G2_LL1941_LOAD_RESISTOR_TOLERANCE_REV0_1.md)
145. [Reproducible LL1941 load resistor tolerance calculation](analysis/phono/ll1941_load_resistor_tolerance.py)

146. [G2 E88CC direct-active MC noise sensitivity at JJ typical point](docs/G2_E88CC_ACTIVE_MC_NOISE_SENSITIVITY_REV0_1.md)
147. [Reproducible E88CC active-MC noise sensitivity calculation](analysis/phono/e88cc_active_mc_noise_sensitivity.py)

148. [G2 explicit MM input-network loading model cross-check](docs/G2_MM_INPUT_NETWORK_LOADING_CROSSCHECK_REV0_1.md)
149. [Reproducible MM input-network loading cross-check](analysis/phono/mm_input_network_loading_crosscheck.py)

150. [G3 50 kΩ binary T-pad all-code thermal-noise analysis](docs/G3_TPAD_ALL_CODE_NOISE_REV0_1.md)
151. [Reproducible all-code T-pad thermal-noise calculation](analysis/volume_control/tpad_all_code_noise.py)

152. [G3 50 kΩ binary T-pad source-impedance sensitivity](docs/G3_TPAD_SOURCE_IMPEDANCE_SENSITIVITY_REV0_1.md)
153. [Reproducible T-pad source-impedance sensitivity calculation](analysis/volume_control/tpad_source_impedance_sensitivity.py)

154. [G3 50 kΩ binary T-pad output-capacitance budget](docs/G3_TPAD_OUTPUT_CAPACITANCE_BUDGET_REV0_1.md)
155. [Reproducible T-pad output-capacitance budget calculation](analysis/volume_control/tpad_output_capacitance_budget.py)

156. [G3 T-pad and E88CC volume-buffer input-capacitance screen](docs/G3_TPAD_BUFFER_INPUT_CAPACITANCE_SCREEN_REV0_1.md)
157. [Reproducible T-pad / E88CC buffer capacitance calculation](analysis/volume_control/tpad_buffer_input_capacitance_screen.py)

158. [G3 volume-control resistor and E88CC buffer partial noise reassessment](docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md)
159. [Reproducible T-pad / E88CC buffer partial noise calculation](analysis/volume_control/tpad_buffer_partial_noise.py)

160. [G3 A-weighted maximum-volume partial noise reassessment](docs/G3_VOLUME_CONTROL_A_WEIGHTED_PARTIAL_NOISE_REV0_1.md)
161. [Reproducible A-weighted T-pad / E88CC partial noise calculation](analysis/volume_control/tpad_buffer_a_weighted_noise.py)

162. [G3 D-026 input-load / passive tone-network output-resistance interface screen](docs/G3_D026_TONE_NETWORK_RTH_INTERFACE_SCREEN_REV0_1.md)
163. [Reproducible D-026 / tone-network output-resistance calculation](analysis/volume_control/d026_tone_network_rth_interface.py)

164. [G3 James passive tone-network loaded MNA screen](docs/G3_JAMES_TONE_NETWORK_LOADED_MNA_SCREEN_REV0_1.md)
165. [Reproducible loaded James tone-network MNA calculation](analysis/volume_control/james_tone_network_loaded_mna.py)

166. [G1 D-026 ECC83S series-grid-source tube-noise MNA screen](docs/G1_D026_ECC83_SERIES_GRID_NOISE_MNA_REV0_1.md)
167. [Reproducible D-026 series-grid-source noise MNA calculation](analysis/line_stage/d026_ecc83_series_grid_noise_mna.py)

168. [G1 D-026 ECC83S resistor thermal-noise MNA screen](docs/G1_D026_ECC83_RESISTOR_NOISE_MNA_REV0_1.md)
169. [Reproducible D-026 resistor thermal-noise MNA calculation](analysis/line_stage/d026_ecc83_resistor_noise_mna.py)

170. [G3 low-loss symmetric James-family passive tone candidate](docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md)
171. [Reproducible loaded passive tone-network MNA and tolerance screen](analysis/volume_control/symmetric_james_tone_network_candidate.py)

172. [G3 passive tone network + D-026 combined loaded MNA screen](docs/G3_D026_COMBINED_TONE_LINE_STAGE_MNA_REV0_1.md)
173. [Reproducible combined G3 tone / D-026 MNA and stability calculation](analysis/line_stage/g3_tone_d026_combined_mna.py)

174. [G3 tone + D-026 combined tube/resistor noise MNA screen](docs/G3_D026_COMBINED_TONE_LINE_STAGE_NOISE_REV0_1.md)
175. [Reproducible combined G3 tone / D-026 noise MNA calculation](analysis/line_stage/g3_tone_d026_combined_noise_mna.py)

176. [G3 maximum-volume T-pad + E88CC + tone + D-026 partial noise budget](docs/G3_PREOUTPUT_PARTIAL_NOISE_BUDGET_MNA_REV0_1.md)
177. [Reproducible combined pre-output partial noise MNA calculation](analysis/line_stage/g3_preoutput_partial_noise_budget_mna.py)

178. [Integrated G3 + D-026 + ECC99 RCA MNA using JJ datasheet capacitances](docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md)
179. [Reproducible integrated RCA transfer and stability MNA](analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py)
180. [Integrated RCA output noise budget — T-pad, E88CC, tone, D-026 and ECC99](docs/G3_D026_ECC99_INTEGRATED_RCA_NOISE_REV0_2.md)
181. [Reproducible integrated RCA noise MNA](analysis/line_stage/g3_tone_d026_ecc99_noise_mna_rev0_2.py)
182. [D-026 ECC83 to parallel ECC99 RCA nonlinear cascade and headroom](docs/G1_G4_D026_ECC99_NONLINEAR_CASCADE_REV0_1.md)
183. [Reproducible D-026/ECC99 nonlinear cascade screen](analysis/line_stage/g3_d026_ecc99_nonlinear_cascade.py)
184. [ECC99 RCA output-stage deterministic corner screen](docs/G4_ECC99_OUTPUT_STAGE_CORNER_SCREEN_REV0_1.md)
185. [Reproducible ECC99 output-stage corner analysis](analysis/rca/ecc99_output_stage_corner_screen.py)
186. [G4 ECC99 single-fault finding and isolated-branch proposal](docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md)
187. [Reproducible isolated-cathode ECC99 branch analysis](analysis/rca/ecc99_independent_cathode_branch_proposal.py)

188. [G4 ECC99 independent-cathode bias-reference tolerance and single-fault screen](docs/G4_ECC99_BIAS_REFERENCE_TOLERANCE_AND_FAULT_SCREEN_REV0_1.md)
189. [Reproducible ECC99 bias-reference fault calculation](analysis/rca/ecc99_bias_reference_fault_screen.py)

190. [Integrated G3 + D-026 + independent-branch ECC99 RCA MNA screen](docs/G3_D026_ECC99_INDEPENDENT_BRANCH_INTEGRATED_MNA_REV0_1.md)
191. [Reproducible independent-branch ECC99 integrated MNA calculation](analysis/line_stage/g3_tone_d026_ecc99_independent_branch_mna.py)

192. [ECC99 independent-branch output coupling capacitor fault voltage and energy screen](docs/G4_ECC99_OUTPUT_CAPACITOR_FAULT_STRESS_REV0_1.md)
193. [Reproducible ECC99 output capacitor fault stress calculation](analysis/rca/ecc99_output_capacitor_fault_stress.py)

194. [ECC99 output-coupling capacitor short loaded DC fault screen](docs/G4_ECC99_OUTPUT_CAPACITOR_SHORT_LOADED_FAULT_REV0_1.md)
195. [Reproducible loaded ECC99 capacitor-short fault calculation](analysis/rca/ecc99_output_capacitor_short_loaded_fault.py)

196. [D-026 + independent-branch ECC99 nonlinear RCA cascade](docs/G3_D026_ECC99_INDEPENDENT_BRANCH_NONLINEAR_CASCADE_REV0_1.md)
197. [Reproducible nonlinear D-026 / independent ECC99 cascade calculation](analysis/line_stage/g3_d026_ecc99_independent_branch_nonlinear_cascade.py)

198. [Integrated independent-branch ECC99 RCA noise budget and bias-reference transfer](docs/G3_D026_ECC99_INDEPENDENT_BRANCH_NOISE_MNA_REV0_1.md)
199. [Reproducible independent-branch RCA noise MNA calculation](analysis/line_stage/g3_tone_d026_ecc99_independent_branch_noise_mna.py)

200. [Candidate RCA output DC monitor filter and trip-time screen](docs/G6_RCA_OUTPUT_DC_MONITOR_FILTER_CANDIDATE_REV0_1.md)
201. [Reproducible RCA output DC monitor filter calculation](analysis/safety/output_dc_monitor_filter_screen.py)

202. [ECC99 cathode-resistor short single-fault protection screen](docs/G4_ECC99_CATHODE_RESISTOR_SHORT_FAULT_SCREEN_REV0_1.md)
203. [Reproducible ECC99 cathode-resistor short sensitivity calculation](analysis/rca/ecc99_cathode_resistor_short_fault_screen.py)

204. [G2 LL1941 1:16 versus 1:32 ratio engineering recommendation](docs/G2_LL1941_RATIO_SELECTION_ENGINEERING_RECOMMENDATION_REV0_1.md)

[LL1941 low-voltage bench characterization protocol proposal](docs/G2_LL1941_BENCH_CHARACTERIZATION_PROTOCOL_PROPOSAL_REV0_1.md)
[LL1941 complete MM-interface load reconciliation](docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md)
[LL1941 1:16 MC input and load-switching implementation proposal](docs/G2_LL1941_1_16_MC_INPUT_LOAD_SWITCHING_IMPLEMENTATION_PROPOSAL_REV0_1.md)
[LL1941 complete-interface load tolerance screen](docs/G2_LL1941_COMPLETE_INTERFACE_LOAD_TOLERANCE_REV0_1.md)
[LL1941 frequency-dependent cartridge-load sweep](docs/G2_LL1941_FREQUENCY_DEPENDENT_LOAD_SWEEP_REV0_1.md)

[LL1941 corrected E96 selectable-load Q1/Q2 headroom screen](docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md)
[Reproducible selectable-load Q1/Q2 headroom calculation](analysis/phono/e88cc_mm_selectable_load_headroom.py)

[Corrected E96-load full-chain 1 kHz phono headroom screen](docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md)
[Reproducible corrected E96 full-chain calculation](analysis/phono/mm_full_chain_selectable_load_1khz.py)

[LL1941 corrected E96 selectable-load MC partial-noise screen](docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md)

[Reproducible LL1941 frequency-dependent cartridge-load sweep](analysis/phono/ll1941_frequency_dependent_load_sweep.py)

[Phono-to-line maximum-volume source-level interface screen](docs/G2_G3_PHONO_TO_LINE_SOURCE_LEVEL_INTERFACE_REV0_1.md)
[Reproducible phono-to-line source-level calculation](analysis/phono/phono_to_line_source_level_interface.py)

[D-026 feasibility screen with corrected MC phono stress levels](docs/G2_G3_D026_PHONO_STRESS_FEASIBILITY_REV0_1.md)
[Reproducible D-026 MC phono stress feasibility calculation](analysis/phono/phono_to_line_d026_feasibility_screen.py)

[Corrected MC phono-to-RCA nonlinear cascade screen](docs/G2_G3_G4_MC_PHONO_FULL_CASCADE_SCREEN_REV0_1.md)
[Reproducible corrected MC phono-to-RCA cascade calculation](analysis/phono/phono_to_line_full_cascade_selectable_load.py)

[Integrated MC phono + G3 pre-output partial noise estimate](docs/G2_G3_INTEGRATED_MC_PREOUTPUT_PARTIAL_NOISE_REV0_1.md)
[Reproducible integrated MC phono / G3 noise calculation](analysis/phono/g2_g3_integrated_mc_preoutput_partial_noise.py)

[LL1941 bench characterization data sheet template](docs/G2_LL1941_BENCH_DATA_SHEET_TEMPLATE_REV0_1.md)


[LL1941 critical bench-evidence review](docs/G2_LL1941_CRITICAL_BENCH_EVIDENCE_REVIEW_REV0_1.md)
[Reproducible LL1941 loaded-Lm margin sensitivity](analysis/phono/ll1941_lm_margin_sensitivity.py)

[LL1941 low-voltage characterization fixture architecture proposal](docs/G2_LL1941_LOW_VOLTAGE_FIXTURE_ARCHITECTURE_PROPOSAL_REV0_1.md)

[Corrected D-026/ECC99 cascade at phono source levels](docs/archive/G2_G3_D026_ECC99_CORRECTED_SOURCE_CASCADE_REV0_1.md)
[Reproducible corrected D-026/ECC99 cascade calculation](analysis/phono/d026_ecc99_corrected_source_cascade.py)

[LL1941 1:16 input schematic and grounding integration](docs/archive/G2_LL1941_INPUT_SCHEMATIC_GROUNDING_INTEGRATION_REV0_1.md)

[Corrected D-026/ECC99 cascade rerun — revision 0.2, including C4 model-domain diagnosis](docs/G2_G3_D026_ECC99_CORRECTED_SOURCE_CASCADE_REV0_2.md)
[Corrected D-026/ECC99 reproducible phase-domain calculation](analysis/phono/d026_ecc99_corrected_source_cascade.py)
[LL1941 1:16 pin-level input and grounding integration — revision 0.2](docs/G2_LL1941_INPUT_SCHEMATIC_GROUNDING_INTEGRATION_REV0_2.md)

[D-026/ECC99 coupled Koren grid-current cascade report](docs/G2_G3_D026_ECC99_COUPLED_GRID_CURRENT_CASCADE_REV0_1.md)
[Reproducible D-026/ECC99 coupled grid-current solver](analysis/phono/d026_ecc99_grid_current_coupled_cascade.py)

[ Stereo LL1941/MM phono input CAD integration](docs/G2_STEREO_PHONO_INPUT_CAD_INTEGRATION_REV0_1.md)
[G2 stereo phono input CAD integration](docs/G2_STEREO_PHONO_INPUT_CAD_INTEGRATION_REV0_1.md)
[Stereo phono input CAD generator](scripts/cad/generate_stereo_phono_input.py)
[Legacy schematic conversion helper](scripts/cad/upgrade_legacy_schematic.py)
[Exported netlist pin-schedule checker](scripts/cad/check_stereo_phono_netlist.py)
