| A_full | 0 | 4 | 4 | C3_SKIP;C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| A4_c4_ignition | 0 | 5 | 4 | C3_SKIP;C4_GATE_PASS;DRYRUN_SHUTDOWN_STUB;IGN c4;MODEL_OK;UPLOAD_OK -c 82/82; |
| B_idle_gate | 8 |  | 0 | CHAIN_ABORT idle_gate;MODEL_OK;UPLOAD_OK -c 82/82; |
| B2_reserve_gate | 8 |  | 0 | CHAIN_ABORT reserve_gate;MODEL_OK;UPLOAD_OK -c 82/82; |
| C_upload_tamper | 10 |  | 0 | DRYRUN_SHUTDOWN_STUB;UPLOAD_FAIL sha256 -c rc; |
| C2_upload_src_missing | 10 |  | 0 | DRYRUN_SHUTDOWN_STUB;UPLOAD_FAIL staged_src_missing dry_chain458_; |
| D_c4_verdict_nonpass | 0 | 4 | 4 | C3_SKIP;C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| E_reuse_miss | 0 | 8 | 0 | C3_SKIP;C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| F_firstfail_b4s30 | 2 | 3 | 4 | CHAIN_STOP c2_b4_carrier_rand_;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| G_gpu_gate | 9 |  | 0 | CHAIN_ABORT gate;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| H_model_missing | 11 |  | 0 | DRYRUN_SHUTDOWN_STUB;MODEL_FAIL missing;UPLOAD_OK -c 82/82; |
| J_firststep_fail | 1 | 1 | 0 | CHAIN_STOP firststep;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| I_dst_in_place | 0 | 4 | 4 | C3_SKIP;C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;MODEL_OK;UPLOAD_OK -c 82/82; |
| K_hold_in_place | 0 | 8 | 8 | C3_SKIP;C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;MODEL_OK;SHUTDOWN_HOLD file present;UPLOAD_DST_IN_PLACE;UPLOAD_OK -c 82/82; |
| L_c3_one_arm_fixture | 0 | 5 | 4 | C4_REFUSED c1_verdict_gate rc=4 ;DRYRUN_SHUTDOWN_STUB;IGN c3;MODEL_OK;UPLOAD_OK -c 82/82; |
