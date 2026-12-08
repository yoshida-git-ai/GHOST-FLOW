# GHOST FLOW

![GHOST FLOW — AWAKENING](docs/assets/ghost-flow-ui-concept.png)

**Adaptive RPA Platform**

*Learn once. Automate repeatedly.*

> Intelligence beyond inference. / 推論を超えた知性。

GHOST FLOW is an experimental, local-first browser automation platform that learns from human workflows, turns repeated procedures into reusable skills, and uses AI only when necessary.

GHOST FLOWは、人間の業務操作を観察し、繰り返し作業を再利用可能なスキルへ変換する次世代RPA構想です。最初の実行環境はChrome拡張機能。行政・企業の定型業務を対象に、低コスト、再現性、監査性、人間による制御を重視します。

**Status: Concept / Pre-alpha — 設計段階。現時点では動作する製品ではありません。**

## Vision

AIに同じ仕事を何度も考えさせるのではなく、一度解決した仕事を手順として記憶し、検証済みの手順を低コストで再実行する。学習とはモデルの再訓練ではなく、手続き的記憶とスキルを蓄積することを指します。

| 従来型RPA | GHOST FLOW（目標） |
|---|---|
| 人間が手順を定義 | 操作記録から手順候補を生成、人間が承認 |
| 固定されたシナリオ | 実行結果や画面変化を検出し改善候補を提示 |
| 決定論的な実行 | 決定論的実行を基本とし必要時のみAIを使用 |

## Core principles

- Local-first: 既定は端末内処理。クラウド送信は明示的許可制。
- AI-on-demand: 検証済みスキルとルールを優先し、必要時のみ推論。
- Human control: 記録、承認、停止、削除を人間が制御。
- Auditable execution: 根拠、実行結果、失敗理由を記録。
- Model independence: AIプロバイダーを交換可能にする。
- Fail closed: 不明な状態で推測して操作を継続しない。

## Architecture

```mermaid
flowchart LR
    A[SPECTRE: Observe] --> B[SYNAPSE: Detect patterns]
    B --> C[CORTEX: Plan]
    C --> D[INSTINCT: Skill library]
    D --> E[IMMUNE: Validate and authorize]
    E --> F[SHELL: Execute]
    F --> G[IMMUNE: Verify]
    G --> H[MEMORY: Record outcome]
    H --> B
    F --> I[NEXUS: Integrations]
```

## Intended use cases

- 許可されたWeb管理画面の設定値を読み取り、基準値との相違を確認。
- テスト環境でフォーム入力や反復操作を再現。
- Google Sheetsへの転記候補、報告書やメールの下書き生成。
- 試験結果の整理と監査証跡の生成。

## Development targets

TypeScript / Chrome Manifest V3 / Side Panel / IndexedDB / optional Gemini Nano / optional Gemini API / optional Google Workspace integration.

まずはAI APIキーなしで操作記録・再生・検証ができるMVPを目指します。対応端末・API・組織ポリシーによる制限は別途検証します。

## Documentation

- [Philosophy](docs/PHILOSOPHY.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Cognitive engine](docs/COGNITIVE_ENGINE.md)
- [Memory and skills](docs/MEMORY.md)
- [Google Workspace integration](docs/GOOGLE_WORKSPACE.md)
- [UI design](docs/UI_DESIGN.md)
- [Roadmap](ROADMAP.md)
- [Security](SECURITY.md)
- [Agent development instructions](AGENTS.md)

## License

Apache License 2.0 (see [LICENSE](LICENSE)). No affiliation with Google or any third-party franchise is implied.
