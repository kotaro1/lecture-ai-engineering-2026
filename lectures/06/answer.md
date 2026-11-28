# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：
  - app/mcp_server.py で、第3回で作った make_quiz を MCP のツールとして公開した（server.tool()(tools.make_quiz)）。エージェント側（mcp_agent.py・mcp_servers.json）は変えていない
  - app/tools.py の make_quiz を改良し、範囲外の回で分かりやすいメッセージを返すようにした
    - 用語集に用語がない回（第99回、実在するが用語がない第5回）：「第N回の用語集にありません。そのため確認問題は作れません。確認問題を作れる回: 第1回、第2回、第3回、第4回、第6回。ユーザーに、この中から回を選んでもらってください。」
    - 0 以下の回：「lecture=0 は回番号として使えません。lecture は1以上の整数で指定してください。確認問題を作れる回: …」
    - 作れる回の一覧は用語集から毎回計算するので、用語集に回を足しても書き換え不要
  - テストを追加した（tests/test_tools.py：範囲外メッセージの内容、tests/test_mcp_server.py：make_quiz が MCP 経由で公開され、結果が戻ること）
- 結果：
  - --list-tools に glossary_make_quiz が増えた。uv run pytest -q は 27 passed
  - 改良前「第99回のクイズを作って」
    - [tool call]   glossary_make_quiz({'lecture': 99})
    - [tool return] glossary_make_quiz -> 第99回の用語集にありません。
    - 回答：正しい回番号（「第1回〜第N回など」）を指定してほしい、と聞き返すだけで、どの回なら作れるかは示せなかった
  - 改良後「第99回／第5回／第0回のクイズを作って」
    - [tool call]   glossary_make_quiz({'lecture': 99})／({'lecture': 5})／({'lecture': 0})
    - [tool return] 上の案内メッセージ（作れる回の一覧つき）
    - 回答：3つとも「確認問題は第1回・第2回・第3回・第4回・第6回で作れる」と一覧を示し、どの回にするかを聞き返した。モデル応答はどれも 2 回で、ツールを何度も呼び直すことはなかった
- 気づき・疑問：
    - 今回は普通の文字列で返したが、例外を投げてMCPのエラーとして返したら、モデルの受け取り方は変わるのか
    - 作れる会をdocstringに最初から書いておけば、範囲外の呼び出し自体が減るが、買いが増えるたびに説明文をかきかえるひつようがある？
    - サーバーを新しく足すほど説明文が増えるが、ツールの選び間違いやコストはどうなるのか。必要なサーバーだけを読み込むには？
    - fetchやAWSなどの外部サーバーに質問内容が送られることを利用者はどう把握すればいいのか
