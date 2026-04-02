# Antigravity Cat-Swarm 🐾🚀

**Multi-agent parallel collaboration for large tasks**
**대규모 태스크를 위한 멀티 에이전트 병렬 협업 도구**

<!-- 
캣-리더(Cat-Leader)의 지휘 아래 여러 캣-크루(Cat-Crew)가 병렬로 협업하여 대규모 태스크를 정밀하게 해결하는 멀티 에이전트 스킬입니다. 
Cat-Swarm is a multi-agent skill designed to solve large-scale tasks with precision through parallel collaboration of several Cat-Crews under the command of a **Cat-Leader**.
-->

## 🌟 Key Features

<!-- 
암시적 포킹(Implicit Forking)과 프롬프트 캐싱(Prompt Caching) 기술을 활용하여 비용을 90% 절감하면서도 강력한 병렬 처리 능력을 제공합니다. 
Utilizes **Implicit Forking** and **Prompt Caching** technologies to reduce costs by 90% while providing powerful parallel processing capabilities.
-->

### 🐾 Leader-Crew Hierarchy

<!-- 
복잡한 작업을 나누어 정복(Divide & Conquer)하는 체계적인 협업 모델을 따릅니다. 
Follows a systematic collaboration model of **Divide & Conquer**:
-->
1.  **Cat-Leader**: Decomposes original tasks and manages common context. (태스크 분할 및 공통 컨텍스트 관리)
2.  **Cat-Crew**: Executes specific sub-missions independently and reports results. (개별 하부 미션 독립 실행 및 보고)

## 🚀 Getting Started

<!-- 
이 패키지는 안티그래비티 프로젝트 폴더 내 `.agents/` 환경으로 스킬과 워크플로우를 이식하여 동작합니다. 
Integrate these skills and workflows into the `.agents/` directory of your Antigravity project folder to begin.
-->

### 1. Execute Swarm Command

<!-- 
복잡한 작업을 수행할 때 다음 명령어를 입력하여 캣-리더를 호출하세요. 
Invoke the Cat-Leader for complex tasks using the following command:
-->
```text
/cat-swarm
```
*   The system will automatically enter the Command Routine to distribute and manage sub-tasks. (시스템이 자동으로 하부 태스크를 분배하고 관리하는 지휘 루틴에 진입합니다.)

### 2. Parallel Processing Limits

<!-- 
동시에 소집할 수 있는 크루의 수는 `config.json`에서 조정 가능하며, 기본값은 **3**으로 설정되어 있습니다. 
The number of crews summoned simultaneously can be adjusted in `config.json`, with a default value of **3**. 
-->

## ⚠️ Safety Warning

<!-- 
캣-스웜 사용 시 주의사항:
Important considerations when using Cat-Swarm:
-->

* **Token Consumption**: Parallel usage increases token usage significantly. (병렬 사용 시 토큰 소모량이 크게 늘어납니다.)
* **Service Policy**: Excessive usage may trigger API safety filters. (과도한 사용은 API 서비스 정책 위반을 유발할 수 있습니다.)

## 🐾 Credits

Developed with the assistance of **Google Antigravity Gemini 3 Flash**.
**구글 안티그래비티 Gemini 3 Flash**의 도움을 받아 제작되었습니다. 🐾

## 📄 License

This project is distributed under the [MIT License](LICENSE).
