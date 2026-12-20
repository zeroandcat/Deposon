#!/bin/sh
U=upstream_dsh
echo "# ev09 dsh 适配门核（上游 rc.4 源级对读）"
cd $U
git log --oneline -1; git rev-parse --short HEAD
echo "## npm dist (npm view @deepseek-ai/dsh, 2026-12-20)"
echo '{"version":"0.3.0-rc.4","dist-tags":{"alpha":"0.3.0-alpha.1","latest":"0.3.0-rc.4","next":"0.3.0-rc.4"}}'
echo "## engines.dsh 满足性（npm 自带 semver 复算）"
node -e "const s=require('/usr/lib/node_modules/npm/node_modules/semver');for(const v of ['0.3.0-rc.4','0.3.0'])console.log(v,'default:',s.satisfies(v,'>=0.1.0 <0.4.0'),'inclPre:',s.satisfies(v,'>=0.1.0 <0.4.0',{includePrerelease:true}))"
echo "## semver 判定源（dsh 自身）"; sed -n 51,52p packages/boot/app-boot/src/plugin-compatibility.ts
echo "## node engines 上游"; sed -n 9p package.json
echo "## mcpManager.register 形"; sed -n 46p packages/mcp/mcp-manager/src/server-row.ts
echo "## ToolDefinition"; sed -n 57,60p packages/core/tools/src/contracts.ts
echo "## CommandDefinition"; sed -n 61,78p packages/interaction/commands/src/index.ts
echo "## systemPrompt options"; sed -n 80,83p packages/core/system-prompt/src/index.ts; sed -n 120,125p packages/core/system-prompt/src/index.ts
echo "## Standard Schema Config 消费面（测试夹具形）"; sed -n 1380p packages/boot/app-boot/tests/app-boot.spec.ts | cut -c1-200
echo "## ctx.effect"; sed -n 169p packages/extensions/cordis-host-runner/src/index.ts
cd ..
echo "## 本地 node $(node --version)（低于上游 ^24.22.3 线＝rc.4 主机实载 0 行使如实注）"
