# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：E3FPFKVL3L0UKH
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-06T16:05:42.820000+00:00 2026/12/06/[$LATEST]3722b3a8afca42539b4dde9597e5a385 Using model: us.amazon.nova-lite-v1:0
2026-12-06T16:05:47.121000+00:00 2026/12/06/[$LATEST]3722b3a8afca42539b4dde9597e5a385 Bedrock response: {"output": {"message": {"content": [{"text": "私は強力な言語モデルであり、さまざまなタスクに対して幅広い知識を持っていますが、特定の「強さ」を測る具体的な基準はありません。自然言語処理、情報提供、テキスト生成、質問応答など多くの分野で役立つことができます。具体的な課題や質問があれば、できるだけ詳細に提供していただければ、最善を尽くしてサポートします。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 7, "outputTokens": 95, "totalTokens": 102, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-06T16:05:47.123000+00:00 2026/12/06/[$LATEST]3722b3a8afca42539b4dde9597e5a385 REPORT RequestId: 295f63ab-bd03-4564-b2f2-b5f3a7608f96	Duration: 5997.52 ms	Billed Duration: 6328 ms	Memory Size: 128 MB	Max Memory Used: 92 MB	Init Duration: 329.85 ms
```

- 気づき・疑問：このアカウントではまだ自分の Bedrock が使えず、ログに `Switching to the shared Bedrock role` が出て共有の Bedrock に切り替わっていた（STEP 5 のフィルタでは出ないので `?Switching` を足して確認）。1 回の応答に約 6 秒かかり、その大半は Bedrock の呼び出しと共有ロールへの切り替え（AssumeRole）の待ち時間だった。ログインせずに API を呼ぶと、Lambda まで届かず API Gateway が 401 を返すため、ログにも何も残らないことを確かめた。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装（基礎・実装まで完了。発展1・発展2 は未着手）
- やったこと：初回デプロイ（36 リソース）と画面からの動作確認、ログイン前の API が 401 になることの確認、`terraform state list` での構成の確認、ログの `usage` と Bedrock の単価からの月額試算。実装では `terraform.tfvars` の `model_id` を `us.amazon.nova-lite-v1:0` → `us.amazon.nova-micro-v1:0` に変え、plan で差分を読んでから apply し、同じ質問で前後を比べたあと、元に戻して plan・apply し、`No changes.` まで確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **動作**：2026-12-06 16:05:42〜16:05:47（UTC。日本時間 12-07 01:05）に画面から質問。ログの `Using model:` は `us.amazon.nova-lite-v1:0`。アカウントの Bedrock が使えず、共有の Bedrock に切り替えて応答（`Switching to the shared Bedrock role` の行あり）。`usage` は入力 7・出力 95・合計 102 トークン、`stopReason` は `end_turn`。`REPORT` は Duration 5997.52 ms（Billed 6328 ms）、Init Duration 329.85 ms（コールドスタート）、Max Memory Used 92 MB / 128 MB。
  - **公開範囲**：
    - 画面の URL（CloudFront）：URL を知っていれば誰でも画面（HTML・JS）を読み込める。S3 バケットは一般公開を禁止し、CloudFront（OAC）経由でしか読めない。
    - API（API Gateway `/chat`）：Cognito のトークンがないと 401 になり、Lambda も呼ばれない（`curl` で `HTTP/2 401` を確認）。
    - サインアップ：画面からはできない。Cognito のユーザーは `allowed_emails` に書いた 1 アドレスだけで、Terraform が管理者として作る。
    - ログインしないとできないこと：質問の送信（＝Bedrock の利用）。画面の表示自体はできる。
    - Lambda を直接呼べるのは、このアカウントの AWS の権限（今回は SSO の Student ロール）を持つ人だけ。
  - **構成**（`terraform state list` のマネージドリソース 36 件）：
    | 役割 | リソース |
    |---|---|
    | 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
    | 画面ファイルの保存 | `aws_s3_bucket.website`、`aws_s3_bucket_policy.website`、`aws_s3_bucket_public_access_block.website`、`aws_s3_bucket_cors_configuration.website`、`aws_s3_object.index_html`、`aws_s3_object.config_js`、`aws_s3_object.frontend["assets/…"]`（2 件） |
    | 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed[0]` |
    | API の入口 | `aws_api_gateway_rest_api.chatbot`、`aws_api_gateway_authorizer.cognito`、`aws_api_gateway_resource.chat`、`aws_api_gateway_method.*`・`integration.*`・`integration_response.*`・`method_response.*`、`aws_api_gateway_gateway_response.cors[*]`、`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod` |
    | アプリの処理 | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic` |
    | 回答の生成（Bedrock を呼ぶ権限） | `aws_iam_role_policy.chat_lambda_bedrock`（`bedrock:InvokeModel`・`InvokeModelWithResponseStream`・共有ロールへの `sts:AssumeRole`）。モデル ID は Lambda の環境変数 `MODEL_ID` |
    | ログ | `aws_cloudwatch_log_group.chat_lambda` |
  - **月額試算**：
    - 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回。1 回あたりのトークン数は、ログの `usage` の大きいほう（入力 11・出力 130。会話を続けると履歴が入力に足されるので、別に「入力 700 トークン（5 往復ぶんの履歴）」の場合も出す）。
    - 単価（Amazon Nova Lite、us-east-1 オンデマンド）：入力 $0.06 / 100 万トークン、出力 $0.24 / 100 万トークン。
    - 推論の月額 = 20,000 ×（11 × 0.06 ＋ 130 × 0.24）/ 1,000,000 = 20,000 × $0.00003186 ≒ **$0.64 / 月**
    - 履歴込み（入力 700）の場合：20,000 ×（700 × 0.06 ＋ 130 × 0.24）/ 1,000,000 ≒ **$1.46 / 月**
    - 参考（推論以外。無料利用枠を引く前の目安。単価は各サービスの料金ページで要確認）：Lambda は 20,000 回 × 約 6.3 秒 × 0.125 GB ≒ 15,800 GB 秒 ≒ $0.26 ＋ リクエスト $0.004、API Gateway（REST）は $3.50 / 100 万件 で ≒ $0.07、CloudWatch Logs は 1 回数 KB で月 100 MB 未満 ≒ $0.05、CloudFront・S3 は画面ファイルが小さいので数セント程度。合計でも月 $1〜2 程度の見込み。
    - 注意：今回は共有の Bedrock に切り替わっていたので、推論の料金は実際には運営のアカウントにかかっている。Lambda は Bedrock の応答を待つ時間も課金されるので、応答時間が長いと Lambda の料金が推論より大きくなる。
- AI ツールを使った箇所と、自分で確かめた範囲：Claude（Claude in Chrome）に、Codespaces のターミナルでの実装（`model_id` の変更・plan・apply・戻し）、ログと `terraform state list` の取得、`answer.md` の下書き（基礎・実装の記録、月額試算）を行わせた。画面へのログインと質問（STEP 5）は自分で行った。片付け（destroy・state バケットの削除）と commit・PR・マージも Claude が行った。
- 気づき・疑問：モデルの変更は環境変数 1 つの in-place 更新で済み、リソースの作り直しがないので、戻すのも同じ手順（tfvars を戻して plan・apply）で 1 分ほどで終わった。一方で `terraform.tfvars` は Git に入っていないので、`git diff` では変更が見えず、戻し忘れに気づきにくい。変更前の値を控えておくか、`terraform plan` が `No changes.` になることで戻ったことを確かめる必要がある。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`simplechat/terraform/terraform.tfvars` の `model_id` を `"us.amazon.nova-lite-v1:0"` → `"us.amazon.nova-micro-v1:0"` に変更。Nova Micro はテキスト専用で単価が Lite より安い（入力 $0.035・出力 $0.14 / 100 万トークン。Lite は $0.06・$0.24）ので、このアプリのようにテキストだけの短い質問なら、品質をどこまで保ったまま料金を下げられるかを確かめるため。共有の Bedrock でも使える Nova のモデルで、リクエストの形式（`messages`・`inferenceConfig`）も同じなので、`index.py` は変えずに済む。
- plan の差分（最後の行と、変わるリソース）：`Plan: 0 to add, 1 to change, 0 to destroy.` 変わるのは `aws_lambda_function.chat`（update in-place）の環境変数 `MODEL_ID` だけで、出力の `model_id` も変わる。

```text
  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
        tags                           = {}
        # (32 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
```

  apply の結果：`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`
- 変更の前後の結果（同じ質問での違い）：質問は「桃太郎の話を3行で教えて」（`aws lambda invoke` で Lambda に同じ本文を送った）。

  | | 変更前（nova-lite） | 変更後（nova-micro） |
  |---|---|---|
  | ログの `Using model:` | `us.amazon.nova-lite-v1:0` | `us.amazon.nova-micro-v1:0` |
  | `usage`（入力 / 出力） | 11 / 130 | 11 / 96 |
  | `REPORT` の Duration | 6175.40 ms（Init 350.31 ms） | 6816.74 ms（Init 324.04 ms） |
  | 回答 | 「昔、ある村に年頃の男の子が生まれましたが、体が弱く…7歳のとき、夢の中に老人が現れ…」と、桃から生まれる話になっておらず、内容が原作と違う（3 文） | 「桃太郎は、大きな桃から現れた鬼退治の犬、猿、キジの仲間と…」と、桃から生まれる・犬猿キジ・鬼退治という筋は合っているが、「無事故で村に帰り」など日本語の不自然さがある（3 文） |

  - どちらも `stopReason` は `end_turn` で、エラーはなし。どちらも共有の Bedrock に切り替えて応答している。
  - 応答時間は、どちらも環境変数の変更で Lambda が作り直された直後の 1 回目（コールドスタート）で、共有ロールへの切り替えも含むので、1 回ずつでは速さの差は判断できない（micro のほうが速いはずだが、今回はむしろ遅かった）。
  - 1 回あたりの推論の料金は、lite が 11×0.06＋130×0.24 = 31.86 / 100 万ドル、micro が 11×0.035＋96×0.14 = 13.83 / 100 万ドルで、約 43%。月 20,000 回なら $0.64 → $0.28。
- 戻し方と、戻した結果：`terraform.tfvars` は Git に入っていないので `git restore` では戻らない。変更前にコピーしておいた `terraform.tfvars` を書き戻し（`model_id = "us.amazon.nova-lite-v1:0"`）、`terraform plan -out=day7.tfplan` で `MODEL_ID` が `"us.amazon.nova-micro-v1:0" -> "us.amazon.nova-lite-v1:0"` の 1 件だけ（`Plan: 0 to add, 1 to change, 0 to destroy.`）であることを確かめてから `terraform apply day7.tfplan`（`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`）。そのあと同じ質問を送り、ログの `Using model:` が `us.amazon.nova-lite-v1:0` に戻ったこと、`terraform plan` が `No changes. Your infrastructure matches the configuration.` になることを確かめた。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済（2026-12-07。`terraform plan -destroy -out=destroy.tfplan` で 36 件が削除されることを確かめてから、その計画を `terraform apply destroy.tfplan` で適用。約 3 分 30 秒。AWS CLI で S3・CloudFront・Lambda・API Gateway・Cognito・CloudWatch Logs・Secrets Manager に simplechat のリソースが残っていないことを確認）
- `terraform destroy` の最後の行：Apply complete! Resources: 0 added, 0 changed, 36 destroyed.（保存した削除の計画を `terraform apply` で適用したため、`Destroy complete!` ではなくこの表示になる。`terraform state list` は 0 件）
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。
