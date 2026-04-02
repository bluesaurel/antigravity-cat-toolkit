# Antigravity Cat-Bridge 🐾🌉

**Knowledge Nexus Skill for Cross-Agent Synchronization**
**에이전트 간 지식 동기화 및 연속성 확보를 위한 지식 넥서스 스킬**

<!-- 
캣-브릿지(Cat-Bridge)는 여러 에이전트가 소환되고 해산되는 복잡한 작업 환경에서, 이룩한 조사 결과와 중간 데이터를 유실 없이 전달하는 '중앙 지식 창구' 역할을 수행합니다. 
Cat-Bridge acts as a **Central Knowledge Nexus** that delivers research results and intermediate data without loss in complex work environments where multiple agents are summoned and dismissed.
-->

## 🌟 Key Features

<!-- 
공유 작업판(Shared Scratchpad) 기술을 활용하여 에이전트 간의 '기억 부조화'를 해결하고 작업의 연속성을 100% 보장합니다. 
Utilizes **Shared Scratchpad** technology to resolve 'memory discordance' between agents and guarantees 100% work continuity.
-->

### 🐾 Knowledge Synchronization

<!-- 
독립 패키지로서 모든 캣-툴킷 패키지가 공통으로 참조하는 지식 채널을 제공합니다. 
As an independent package, it provides a knowledge channel commonly referenced by all Cat-Toolkit modules:
-->
1.  **Shared Scratchpad**: `.agents/scratchpad/` (Hidden directory)
2.  **Atomic Records**: Project analysis, logic flows, and global constants are saved as independent markdown files.
3.  **Nexus Link**: Automated context absorption when a new agent arrives.

## 🚀 Getting Started

<!-- 
이 패키지는 안티그래비티 프로젝트 폴더 내 `.agents/` 환경으로 스킬을 이식하여 동작합니다. 
Integrate this skill into the `.agents/` directory of your Antigravity project folder to begin.
-->

### 📜 Command Usage

<!-- 
에이전트에게 지식 공유를 명시적으로 요청하거나, 에이전트가 스스로 판단하여 브리지를 이용합니다. 
Explicitly request knowledge sharing from the agent, or the agent uses the bridge autonomously:
-->
```text
/cat-bridge [sync|read|write]
```
*   **`sync`**: Sync all current session knowledge to the scratchpad. (현재 세션의 모든 지식을 스크래치패드에 동기화)
*   **`read`**: Read existing scratchpad content to absorb context. (기존 스크래치패드의 내용을 읽어 맥락 흡수)
*   **`write [filename]`**: Record specific knowledge to a file. (특정 지식을 파일로 기록)

## 🐾 Credits

Developed with the assistance of **Google Antigravity Gemini 3 Flash**.
**구글 안티그래비티 Gemini 3 Flash**의 도움을 받아 제작되었습니다. 🐾

## 📄 License

This project is distributed under the [MIT License](LICENSE).
