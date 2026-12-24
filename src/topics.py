# トピックスのデータと生成スクリプト
# 使い方: python3 src/topics.py
#   - public/index.html の「トピックス」欄（<!--TOPICS-->〜<!--/TOPICS-->）を更新
#   - public/topics/index.html（一覧ページ）の本文を更新
# 新しいトピックは TOPICS の先頭に足してください（新しい順）。
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# cat: seido=制度改正 / kigen=期限・受付 / kaisetsu=解説 / oshirase=お知らせ
CATS = {"seido": "制度改正", "kigen": "期限・受付", "kaisetsu": "解説", "oshirase": "お知らせ"}

TOPICS = [
    dict(id="dips2-rinji-maintenance", date="2026-12-18", cat="oshirase",
         title="ドローン情報基盤システム（DIPS2.0）が12月18日（金）23時ごろから臨時停止、再開時期は未定と告知",
         lead="国土交通省航空局は、サーバ証明書の失効措置に伴う臨時メンテナンスのため、12月18日（金）23時ごろからDIPS2.0が使えなくなると告知しました。告知の時点では再開時期は未定で、決まり次第知らせるとされています。",
         body=["航空局の「無人航空機（ドローン・ラジコン機等）の飛行ルール」のページに、「【重要】DIPS2.0臨時メンテナンス（12月18日 23:00頃～）について」として掲載されたものです。理由は、セコムトラストシステムズ株式会社によるサーバ証明書の失効措置に伴うメンテナンスとされています。DIPS2.0は、機体登録、飛行許可・承認の申請、飛行計画の通報などに使うシステムです。",
               "告知では、飛行を予定している人に、できるだけ早めに飛行計画を通報するよう求めています。また、メンテナンスのために事前の通報ができない場合の取扱いは、事後通報の方法も含めて改めて案内するとしています。詳しい内容と最新の情報は、DIPSのお知らせ欄と航空局の案内で確かめるよう示されています。",
               "沖縄でも、農地や造成地の現況撮影、太陽光発電設備の点検などでドローンを使う場面は多くあります。停止中に許可・承認が必要な飛行を予定している方は、飛行計画の通報ができない場合の扱いが示されるまで、航空局とDIPSのお知らせ欄で最新の案内を確かめてから飛行の段取りを決めてください。許可・承認の申請や機体登録を急ぐ案件は、再開後に手続が集中することも見込んで、日程に余裕をもたせることをおすすめします。"],
         src=("国土交通省「無人航空機（ドローン・ラジコン機等）の飛行ルール」（【重要】DIPS2.0臨時メンテナンス（12月18日 23:00頃～）について）", "https://www.mlit.go.jp/koku/koku_tk10_000003.html"),
         src2=("ドローン情報基盤システム2.0（DIPSお知らせ欄）", "https://www.ossportal.dips.mlit.go.jp/portal/noticeList/")),
    dict(id="itoman-noushin-moushide", date="2026-12-18", cat="kigen",
         title="糸満市　農振計画の全体見直しに伴う農振除外・編入の申出は12月25日（金）まで",
         lead="糸満市は、農業振興地域整備計画の全体見直しにあわせて、農用地区域からの除外・編入の申出を受け付けています。受付は令和8年12月25日（金）までで、市役所2階の農政課窓口に書類を出します。",
         body=["市のページによると、受付期間は令和8年10月22日から12月25日まで（土日・祝日を除く）、受付時間は9時から16時まで（12時から13時を除く）です。申出ができるのは土地の所有者で、代理人が出す場合は委任状を付けます。必ず出す書類は、農用地区域変更申出書、変更を希望する土地の公図の写しと登記簿謄本の写し、建物や施設の配置図などの事業計画書です。相続の登記がされていない土地や共有名義の土地では、相続関係を示す書類や権利者全員の同意書も必要になります。様式と記載例は市のページに掲載されています。",
               "除外は、農振法第13条第2項の要件をすべて満たす場合に限られ、市も、申出をしても必ず認められるとは限らないと明記しています。代わりになる農用地区域外の土地がないこと、除外する面積が必要最小限であること、土地改良などの基盤整備事業の完了の翌年度から8年以上たっていることなどが要件です。また、農地転用の許可の見込みがない第1種農地や、周りを農用地に囲まれている農地などは、要件を満たさないと判断される例として挙げられています。編入の申出は様式が別なので、電話で問い合わせるよう案内されています。",
               "市のページには、この期間のあとにいつ受け付けるかは書かれていません。糸満市で農用地区域内の土地に住宅や倉庫、資材置場などを計画している方は、締切までに公図・登記簿・配置図をそろえられるかをすぐに確かめてください。除外が決まったあとも、農地法の転用許可や、場所によっては開発許可などの手続が別に必要です。書類が間に合うかどうか迷う場合は、早めに市の農政課（098-840-8134）に相談することをおすすめします。"],
         href="/noushin-jogai/", more="農振除外のページへ",
         src=("糸満市「糸満農業振興地域整備計画全体見直しに伴う農用地区域変更申出について」", "https://www.city.itoman.lg.jp/soshiki/18/39234.html"),
         end="2026-12-25T16:00:00+09:00"),
    dict(id="okinawa-morido-shorui-check", date="2026-12-18", cat="kaisetsu",
         title="沖縄県の盛土規制法の許可申請　添付図書のチェックリストを申請書に添えて窓口に出します",
         lead="沖縄県は、盛土・切土の許可申請で使う「許可申請書類一覧チェックリスト」を公開しています。添付した図書に印を付け、漏れがないかを確かめたうえで、このリストも申請書と一緒に窓口に出すよう求めています。",
         body=["チェックリストでは、必ず出す図書と、該当する場合に出す図書が分けられています。必ず出すものは、許可申請書、位置図（縮尺1万分の1以上）、地形図（縮尺2,500分の1以上で、2mごとの等高線を入れたもの）、土地の平面図と断面図（いずれも2,500分の1以上）、排水施設の平面図（500分の1以上）、土地と付近の状況の写真、申請者の住所・氏名を証明する書類、資金計画書、土地所有者等の全員の同意を得たことを示す書類、説明会などで周辺の住民に工事の内容を周知したことを示す報告書です。",
               "該当する場合に出すものとして、崖・擁壁・崖面崩壊防止施設の断面図や背面図（50分の1以上）、擁壁の構造計算書、盛土や崖面の安定計算書が挙げられています。高さ5mを超える擁壁や、面積1,500㎡を超える盛土・切土の排水施設を設計する場合は、設計者が政令の資格をもつことを示す書類も必要です。このほか、工事主の資力・信用や工事施行者の能力に関する申告書、土地の求積図など、県の規則で定める書類が求められることもあります。",
               "土地所有者等の全員の同意と周辺住民への周知は、図面がそろってからでは間に合わないことが多い準備です。共有名義や相続登記がされていない土地を含む計画、住宅地に近い造成では、測量や設計と並行して、同意をもらう相手と周知の範囲を早めに整理しておくことをおすすめします。様式や必要書類は改められることがあるため、申請の前に県の最新の資料で確かめてください。那覇市の区域は那覇市の取扱いをご確認ください。"],
         href="/morido-kisei/", more="盛土規制法の手続のページへ",
         src=("沖縄県「許可申請書類一覧チェックリスト（盛土・切土）」（PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/041/566/261001moridosyoruicheck.pdf")),
    dict(id="motobu-noushin-minaoshi", date="2026-12-14", cat="kigen",
         title="本部町　農振計画の全体見直しを開始、意向申出の受付は令和9年4月上旬〜5月下旬の予定（個別の除外は一時停止中）",
         lead="本部町は、令和8年度から本部農業振興地域整備計画の全体見直しを行うと公表しました。令和9年1月から2月に各行政区で説明会を開き、除外・編入の意向申出は令和9年4月上旬から5月下旬に受け付ける予定です。",
         body=["町のページに示された予定では、令和9年1月中旬から2月下旬に各行政区の公民館などで説明会（いずれも午後6時30分から）を開き、4月上旬から5月下旬に意向申出を受け付けます。そのあと現地調査や関係機関の意見聴取、沖縄県との調整・協議を経て、令和11年3月下旬に計画を決める予定です。説明会は、所有している農地のある区への参加が勧められていますが、ほかの区の説明会にも参加できます。申出の受付期間と提出書類は、確定してから掲載するとされており、日程はあくまで予定とされています。",
               "また、全体見直しとは別に個別に行う一部除外（農用地区域からの除外・編入）と、農業用倉庫や畜舎などへの用途区分の変更は、令和8年度から一時停止されています。再開は未定で、全体見直しの完了後とされています。",
               "本部町で農用地区域内の土地に住宅や事業用の施設を計画している方にとっては、今回の全体見直しが当面の除外の機会になります。申出の時期に慌てないよう、説明会で制度の説明を聞き、土地の公図・登記の状況や計画の配置を早めに整理しておくことをおすすめします。除外が決まったあとも、農地法の転用許可などの手続が別に必要です。問い合わせ先は、本部町役場 農林水産課 農地担い手支援班（0980-47-2412）です。"],
         href="/noushin-jogai/", more="農振除外のページへ",
         src=("本部町「本部農業振興地域整備計画（農振計画）の全体見直しについて」", "https://www.town.motobu.okinawa.jp/doc/2026121400039")),
    dict(id="uruma-ichishitei-tetsuzuki", date="2026-12-14", cat="kaisetsu",
         title="うるま市の道路位置指定　開発面積3,000㎡未満が対象、本申請の前に事前相談・事前審査で書類をそろえる流れです",
         lead="うるま市建築行政課の「道路位置指定の手続きの流れ」では、道路位置指定の事前相談は開発面積3,000㎡未満までとされ、3,000㎡以上は都市計画法の開発許可が必要とされています。承諾書・同意書をもらう人の範囲は、事前に市の担当者と調整するよう求められています。",
         body=["市の資料では、事前相談のあと、必要に応じて書類一式を出す事前協議・事前審査を経て、本申請（手数料を納めてから受付）、書類審査、道路位置指定書の交付、指定・告示、工事着手届、工事完了届と現場検査へと進む流れが示されています。道路の土地の所有者や借地権者・抵当権者などの承諾書には実印を押し、印鑑登録証明書（申請前3か月以内）を付けます。土地・建物の登記事項証明書は申請前6か月以内のものが必要です。申請の代理人と図面の作成者は、建築士・測量士・土地家屋調査士とされています。手数料は、道路面積500㎡以下が38,000円、500㎡を超えると50,000円です。",
               "また、道路の土地が農地であれば農地法の許可書または現況証明書、里道や水路敷を含む場合は管理者の承諾書、工事面積が1,000㎡以上なら赤土等流出防止条例の届出の写しなども求められます。指定のあとは、道路部分を分筆して地目を公衆用道路に変えることも必要です。",
               "うるま市で宅地の分譲や奥まった土地への建築のために道路をつくる計画では、承諾・同意をもらう相手が多く、印鑑証明書や登記事項証明書の有効期間もあるため、書類集めの順番が日程を左右します。農地転用や里道の手続が先に必要になることもあるので、市の事前相談の段階で全体の手続をまとめて確かめておくことをおすすめします。道路位置指定の取扱いは市や土木事務所の管轄ごとに異なるため、土地のある地域の基準で確かめてください。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("うるま市建築行政課「道路位置指定の手続きの流れ」（PDF）", "https://www.city.uruma.lg.jp/documents/2328/ichisitei_tetuduki_r080408_1.pdf")),
    dict(id="juyo-tochi-kaisei", date="2026-12-11", cat="seido",
         title="改正重要土地等調査法が成立　規制区域の土地・建物の売買に国の事前許可（令和8年12月11日）",
         lead="防衛関係施設や海上保安庁の施設の周辺、無人の国境離島などを「規制区域」とし、その中の土地・建物の所有権の移転に内閣総理大臣の事前の許可を求める改正法案が、12月11日の参議院本会議で可決・成立しました。施行は公布から1年6か月以内で、具体的な区域はこれから指定されます。",
         body=["改正されるのは、いわゆる重要土地等調査法（重要施設周辺及び国境離島等における土地等の利用状況の調査及び利用の規制等に関する法律）です。参議院の議案情報によると、法案は令和8年10月23日に提出され、衆議院で11月24日に可決、参議院では12月10日の内閣委員会を経て、12月11日の本会議で可決されました。題名は「…利用状況の調査並びに利用及び取得の規制等に関する法律」に改められます。",
               "内閣官房の法案の概要と法案本文によると、内閣総理大臣は、今の特別注視区域のうち、精密な装備品などがある防衛関係施設や海上保安庁の施設の周囲（概要では、おおむね1,000メートル）や、住所を有する人がいない国境離島の区域を「規制区域」に指定できるようになります。規制区域内の土地等の所有権を移転するときは、事前に内閣総理大臣の許可を受ける必要があり、許可を受けない移転は効力を生じません。賃貸借などの使用・収益の権利は、事後の届出の対象とされています。許可を受けずに引き渡しなどをした場合などには、3年以下の拘禁刑または300万円以下の罰金の罰則が新しく設けられます。施行は、公布の日から1年6か月を超えない範囲で政令で定める日です。",
               "沖縄県内には自衛隊や海上保安庁の施設、国境離島が多くあります。ただし、どの土地が規制区域に入るかは、今後の区域の指定を待たないと分かりません。施設の周辺で土地の売買や、資材置場・事業用地の取得を考えている方は、区域の指定の公表を確かめ、契約の時期や条件（許可を受けられなかったときの扱いなど）を、早めに関係者で話し合っておくことをおすすめします。"],
         src=("参議院「議案情報 第222回国会 閣法第18号」", "https://www.sangiin.go.jp/japanese/joho1/kousei/gian/222/meisai/m222080222018.htm"),
         src2=("内閣官房「重要土地等調査法の一部を改正する法律案の概要」（PDF）", "https://www.cao.go.jp/houan/pdf/222/222_1gaiyou.pdf")),
    dict(id="jikoyou-jutaku-kanwa", date="2026-12-05", cat="kaisetsu",
         title="糸満市など7市町村の市街化調整区域　自己用住宅の許可要件が緩和される区域があります",
         lead="豊見城市・糸満市・西原町・南風原町・八重瀬町・北中城村・中城村の市街化調整区域の一部は、自分が住む一戸建て住宅に限って、開発許可などの要件が緩和される区域に指定されています。区域は地図で決まっているため、まず土地が区域内かどうかの確認が必要です。",
         body=["沖縄県は、都市計画法第34条第11号・第12号にもとづいて「自己用住宅の立地緩和区域」を指定しています。県のページでは、主な条件として、自分が住む住宅を持っていない人が行う開発行為等であること、予定建築物が自分が住む一戸建ての住宅であること、敷地面積が150平方メートル以上であることなどが示されています。区域の詳しい図面は、各市町村の開発担当の窓口で閲覧できます。",
               "なお、令和8年5月26日の沖縄県開発審査会では、「市街化調整区域内における緩和区域の一部見直しについて」が議題となり、意見聴取が行われました。見直しの具体的な内容は公表されていないため、過去に区域内と確認した土地でも、計画の前に最新の区域図で確かめ直すことをおすすめします。",
               "緩和区域であっても、開発許可や建築許可の手続そのものが不要になるわけではありません。土地が農地であれば農地法の許可も必要になり、農振農用地であれば先に農振除外が必要です。糸満市など南部で家を建てるための土地を検討するときは、区域・面積・申請する人の条件を、購入や造成の前にそろえて確認してください。"],
         src=("沖縄県「市街化調整区域内の自己用住宅の開発許可等の一部緩和」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013503/1013323.html"),
         src2=("沖縄県「令和8年度第1回沖縄県開発審査会」", "https://www.pref.okinawa.lg.jp/kensei/shingikai/1014397/1014565/1014567/1040218.html")),
    dict(id="saiene-guide", date="2026-12-03", cat="kaisetsu",
         title="太陽光の事前周知措置　配付資料に書くことと周知文の例を掲載しました",
         lead="FIT・FIPの認定申請や発電所の名義変更の前に必要な「事前周知措置」。説明会とのちがい、100mの範囲の測り方、配付資料の項目、周知文の書き出し例、売買のときの注意点までまとめました。",
         body=["事前周知は、あいさつのチラシではなく、説明会で話す内容をすべて書面で伝える手続きです。名義変更の場合は、契約後から変更認定申請の3か月前までに、売主と買主の連名で行います。"],
         href="/saiene-shuchi/", more="太陽光の事前周知措置のページへ"),
    dict(id="saiene-fee", date="2026-12-03", cat="oshirase",
         title="太陽光の事前周知措置の報酬の目安を掲載しました",
         lead="再エネ特措法にもとづく事前周知措置は、300,000円からお引き受けしています。対象の整理、100m範囲の図面、配付資料・回答文案、概要報告書などの作成に加え、名義変更の場合は変更認定申請まで含みます。",
         body=["配付の作業（ポスティング・戸別訪問）は別途料金です。周知の範囲などによって変わるため、お見積りしてからお引き受けします。"],
         href="/saiene-shuchi/#price", more="事前周知措置の報酬の目安へ"),
    dict(id="nouchi-fee", date="2026-12-03", cat="oshirase",
         title="農地転用（農地法4条・5条許可）の報酬の目安を掲載しました",
         lead="農地法4条・5条の許可は200,000円からお引き受けしています。許可後の利用状況報告・完了報告・現況証明願まで含めた金額です。",
         body=[], href="/nouchi-tenyou/", more="農地転用のページへ"),
    dict(id="nanjo-noushin", date="2026-12-02", cat="kigen",
         title="南城市　農振除外・編入の申出の受付（令和8年12月7日〜令和9年2月5日）",
         lead="南城市で、農業振興地域整備計画の見直しにともなう農振除外・編入の申出の受付が予定されています。受付期間を過ぎると、次の機会まで待つことになります。",
         body=["除外には6つの要件をすべて満たす必要があり、図面や理由書の準備に時間がかかります。対象の土地がある方は、早めに要件の確認を始めることをおすすめします。"],
         href="/noushin-jogai/#minaoshi", more="農振除外のページ（締切までの日数）へ",
         end="2027-02-05T16:00:00+09:00"),
    dict(id="okinawa-kaihatsu-tesuryo", date="2026-10-01", cat="seido",
         title="沖縄県　開発行為許可申請などの手数料を改定（令和8年10月1日以降の受付分から）",
         lead="沖縄県は、物価や人件費の上昇を理由に、都市計画法にもとづく開発行為許可申請などの手数料を改定しました。令和8年10月1日以降に受け付ける申請から、改定後の手数料が適用されます。",
         body=["県建築指導課の資料では、開発行為許可申請（法第29条）、予定建築物等以外の建築等許可申請（法第42条）、建築物の特例許可申請（法第41条）、市街化調整区域での建築等許可申請（法第43条）、地位の承継承認申請（法第45条）、開発登録簿の写しの交付（法第47条第5項）の手数料が改定の対象とされています。例えば、自分が住むための0.1ヘクタール未満の開発行為許可申請は8,600円から12,000円に、法第43条の建築等許可申請の0.1ヘクタール未満は6,900円から9,200円に上がりました。一方、変更の許可申請（法第35条の2）と諸証明の手数料は改定されていません。",
               "見積りや資金計画で、以前の手数料の額を使っていると、申請の段階で金額が合わなくなります。県内でも、開発許可の事務を市が行っている地域では、市の定める手数料が適用されるため、土地のある市町村の窓口でも確かめてください。市街化調整区域での住宅の建築や、農地転用と開発許可を同時に申請する計画では、最新の手数料で費用を見込んでおくことをおすすめします。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県土木建築部建築指導課「開発行為許可申請等手数料の改定について」（PDF）", "https://www.pref.okinawa.lg.jp/_res/projects/default_project/_page_/001/040/618/tesuryokaitei.pdf")),
    dict(id="morido-kaihatsu-minashi", date="2026-10-01", cat="kaisetsu",
         title="沖縄県の盛土規制法　開発許可を受けた工事でも、中間検査・定期報告や擁壁の除却などの届出が必要な場合があります",
         lead="沖縄県の盛土規制法の説明会資料（令和8年7月）では、都市計画法の開発許可を受けた工事は盛土規制法の許可申請と完了検査が不要になる一方、中間検査と定期報告は該当する場合に必要とされています。擁壁などを除却する工事や、公共施設用地を宅地・農地に転用したときの届出も別に定められています。",
         body=["沖縄県建築指導課盛土対策班の「令和8年度 沖縄県盛土規制法説明会」資料では、都市計画法第29条第1項・第2項の開発許可を受けた場合、盛土規制法の許可申請、完了検査、特定盛土等規制区域での工事の届出は不要とされています。一方、中間検査と定期報告は「該当する場合必要」とされています。中間検査は、排水施設を設置して見えなくなる部分がある一定規模以上の工事が対象で、定期報告は、工事期間が3か月を超える一定規模以上の工事について3か月ごとに行うものです。資料の流れ図では、開発許可の審査と完了検査は開発許可の窓口、中間検査と定期報告は県に出す形になっています。",
               "また、規制区域の中で、高さが2mを超える擁壁や崖面崩壊防止施設、地表水などを排除する排水施設、地滑り抑止ぐいなどの全部または一部を除却する工事は、着手の前に届出が必要です（盛土規制法第21条第3項・第40条第3項）。公共施設用地を宅地または農地に転用したときは、転用した日から14日以内の届出が必要です（同法第21条第4項・第40条第4項）。なお、この資料は那覇市を除く県内の運用についてのもので、那覇市の運用は那覇市に確認するよう書かれています。",
               "開発許可を受ければ盛土規制法の手続はすべて済む、と考えていると、工事中の検査や報告、古い擁壁を撤去するときの届出が漏れることがあります。宅地の分譲や資材置場の造成、古い擁壁のやり替えを含む計画では、工事の期間・規模・擁壁の高さを早めに整理し、どの手続が残るかを工事の段取りに組み込んでおくことをおすすめします。資料には説明会の内容に変更が生じることがあるとも書かれているため、手続の前に県の最新の取扱いを確かめてください。"],
         href="/morido-kisei/", more="盛土規制法の手続のページへ",
         src=("沖縄県「令和8年度 沖縄県盛土規制法説明会」資料（PDF）", "https://www.pref.okinawa.lg.jp/_res/projects/default_project/_page_/001/040/342/r8-7shiryou_1.pdf")),
    dict(id="morido-kenchiku-kakunin", date="2026-10-01", cat="seido",
         title="沖縄県　建築確認の申請に盛土規制法に適合していることが分かる書類の添付が必要に（令和8年10月1日〜）",
         lead="盛土規制法は、建築基準法の「建築基準関係規定」になっています。沖縄県は、令和8年10月1日以降に確認済証が交付される建築確認では、盛土規制法に適合していることが分かる書類を申請書に添付する必要があると案内しています。",
         body=["沖縄県建築指導課の資料「盛土規制法の運用開始に伴う建築確認の取扱い」では、添付する書類が場合ごとに示されています。盛土規制法の許可を受けている場合は「許可証の写し」と「許可時の平面図の写し」（または、県の建築指導課盛土対策班に申請する、同法施行規則第88条にもとづく証明書）、都市計画法の開発許可を受けている場合は「都市計画法に適合していることが分かる書類」です。許可・届出が要らない場合は「盛土規制法の許可・届出の要否に係る自己申告シート」を使い、適用除外の工事などに当たる場合は第88条にもとづく証明書を添付します。",
               "擁壁などの工作物については、10月1日以降は、確認済証を取得していても盛土規制法の許可を受ける必要がある場合があると示されています。確認申請と盛土規制法の手続のどちらを先に進めるかは、工事の着手の状況によって扱いが分かれるため、資料の図で確かめる必要があります。",
               "家や倉庫を建てる前に造成や擁壁の工事がある計画では、建築確認の段階になってから盛土規制法の許可が必要と分かると、工事の予定が大きく遅れることがあります。土地の購入や農地転用の計画の段階で、規制区域・盛土や切土の規模・擁壁の有無を確かめ、どの書類で適合を示すかを決めておくことをおすすめします。なお、那覇市の区域は那覇市が規制区域を指定しているため、取扱いは那覇市の窓口でご確認ください。"],
         href="/morido-kisei/", more="盛土規制法の手続のページへ",
         src=("沖縄県「盛土規制法の運用開始に伴う「建築基準法確認申請」の取扱い」（PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/031/028/r8-9morido-kenchiku.pdf"),
         src2=("沖縄県「宅地造成及び特定盛土等規制法（通称「盛土規制法」）」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1031028.html")),
    dict(id="morido-okinawa", date="2026-10-01", cat="seido",
         title="沖縄県で盛土規制法の運用が始まりました（令和8年10月1日）",
         lead="令和8年10月1日から、沖縄県内のほぼ全域が「宅地造成等工事規制区域」または「特定盛土等規制区域」に指定されました。那覇市の区域は那覇市が指定しています。",
         body=["規制区域の中では、一定規模以上の盛土・切土・土石の堆積に、許可または届出が必要です。農地や山林でも、土地の用途にかかわらず対象になります。",
               "都市計画法の開発許可を受けた工事は、盛土規制法の許可を受けたものとみなされます。一方、指定日より前に開発許可を受けていても、指定日の時点で工事に着手していなければ、改めて盛土規制法の許可が必要です。指定日より前に着手済みで未完了の工事は、指定日から21日以内（令和8年10月22日まで）の届出が必要でした。",
               "農地転用や資材置場の造成、太陽光発電所の設置など、土を動かす計画では、まず規制区域と規模の確認から始めます。"],
         src=("沖縄県「宅地造成及び特定盛土等規制法（通称「盛土規制法」）」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1031028.html"),
         src2=("沖縄県「盛土規制法の運用開始に伴う開発許可の取扱い」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1040615.html")),
    dict(id="morido-fuyou-kouji", date="2026-09-30", cat="kaisetsu",
         title="沖縄県の盛土規制法の手引き　許可・届出が要らない工事の範囲と、工事現場での土の仮置きの条件",
         lead="沖縄県の「盛土規制法に関する許可申請等の手引き」（令和8年10月版）は、許可・届出が要らない工事として、公共施設用地での盛土等、耕起や整地などの通常の営農行為、一定規模以下の工事などを挙げています。一方で、農地の嵩上げなどでも、通常の営農の範囲を超えるものや、あとで農地以外に転用するものは許可等が必要とされています。",
         body=["手引きでは、道路・公園・河川などの公共施設用地で行う盛土等は盛土規制法が適用されないとされています。また、所有者や耕作者が自らの営農のために行う耕起・整地・表土の補充などは「通常の営農行為」として許可・届出が要りません。ただし、表土の補充やほ場の大区画化、嵩上げなどの農地改良であっても、通常の営農の範囲を超えて盛土・切土をする場合や、工事のあとに農地以外の目的に転用する場合、自分の所有地や耕作地以外の農地で行う場合は、通常の営農行為に当たらず許可等が必要とされています。判断に迷うときは県の農政経済課に確認するよう書かれています。",
               "工事の現場やその付近に、その工事で使う土石や工事で出た土石を一時的に置くこと（仮置き）も、許可・届出は不要とされています。条件として、本体工事の主任技術者などが工事と一体で管理すること、置く期間が原則として本体工事の着工から完了までであることが示され、あわせて、工事に付随する堆積であること・堆積の期間・工事主と工事施行者の氏名と連絡先を書いた看板を、現場の付近の見やすい場所に掲示するよう求めています。なお、県の「許可不要工事一覧」には看板などの条件までは書かれていないため、手引きの本文とあわせて確かめる必要があります。",
               "農地転用の前に土を入れて高さをそろえる計画や、資材置場・太陽光の用地で土を動かす計画では、「農地の手入れだから」「工事中の仮置きだから」と考えて手続をしないまま進めると、盛土規制法の許可が必要だったと後から分かることがあります。手引きには今後の運用で随時修正されることがあるとも書かれているため、着手の前に最新の手引きで要否を確かめ、建築確認に使う自己申告シートの作成もあわせて準備しておくことをおすすめします。那覇市の区域は那覇市の取扱いをご確認ください。"],
         href="/morido-kisei/", more="盛土規制法の手続のページへ",
         src=("沖縄県「盛土規制法許可申請等の手引き」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1040633.html"),
         src2=("沖縄県「盛土規制法に関する許可申請等の手引き（令和8年10月）表紙・目次・第1～2章」（PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/040/633/261001koushintebiki01-02.pdf")),
    dict(id="kendo-hozen-jourei", date="2026-07-07", cat="kaisetsu",
         title="沖縄県県土保全条例　3,000平方メートル以上の造成は、建物を建てない目的でも知事の許可が必要です",
         lead="沖縄県県土保全条例では、3,000平方メートル以上の一団の土地で開発行為をする事業主は、知事の許可を受けなければ工事に着手できません。土地の利用目的は問われず、県は原則として平均土工高30センチメートル以上の造成を形状の変更として扱っています。",
         body=["県のページでは、開発行為を「切土、盛土又は整地によって土地の物理的形状を変更すること」とし、土地の利用目的は問わないとしています。形状の変更に当たるかどうかは、原則として平均土工高（切土量と盛土量の合計を、切土・盛土をする土地の合計面積で割った値）が30センチメートル以上かどうかで判断されます。一方、都市計画法・森林法・自然公園法などの個別の法律で知事が関与する開発行為、国や地方公共団体などが行う開発行為、農林漁業を目的とする一定の行為は、この条例の対象外とされています。",
               "手続は、市町村の開発担当課での事前相談（個別の法律の確認）、県の県土・跡地利用対策課での事前相談のあと、事前協議、許可申請へと進みます。3万平方メートル以上の開発行為は、あらかじめ知事と協議して同意を得る必要があり、土地開発審査会にも諮られます。県が示す標準処理期間は、事前協議が50日間、許可が40日間（3万平方メートル以上は70日間）で、書類の補正にかかる期間は含まれません。許可を受けずに開発行為をした場合の罰則も定められています。",
               "駐車場や資材置場、太陽光発電の用地など、建物を建てない造成は、都市計画法の開発許可が要らない場合でも、この条例の許可が必要になることがあります。農地であれば農地法の手続も別に必要です。3,000平方メートル前後の土地を造成する計画では、面積と切土・盛土の量を早めに整理し、市町村と県の窓口でどの法令の手続が必要かを確かめてから、工事や契約の日程を組むことをおすすめします。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県「沖縄県県土保全条例に基づく開発許可等」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1013448.html"),
         src2=("沖縄県「沖縄県県土保全条例に係る標準処理期間」（PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/013/448/kendohozen_hyoujyunsyorikikan.pdf")),
    dict(id="saiene-gl-2026", date="2026-04-01", cat="seido",
         title="説明会及び事前周知措置実施ガイドラインが改訂されました（2026年4月）",
         lead="再エネ特措法にもとづく説明会・事前周知措置のガイドラインが、2025年4月に続いて2026年4月にも改訂されました。",
         body=["林地開発許可や盛土規制法の許可などが必要な事業では、許可の申請前と、許可を受けたあと認定申請の3か月前までの、複数の時期に説明会等を行う必要があります。沖縄県で盛土規制法の運用が始まったことで、造成をともなう太陽光の計画は、この点の確認がより重要になっています。"],
         href="/saiene-shuchi/", more="太陽光の事前周知措置のページへ",
         src=("資源エネルギー庁「説明会及び事前周知措置」", "https://www.enecho.meti.go.jp/category/saving_and_new/saiene/kaitori/setsumeikai.html")),
    dict(id="ichishitei-douro-shoumei", date="2026-03-10", cat="kaisetsu",
         title="沖縄県　位置指定道路の番号・指定日の調べ方と、台帳の証明（手数料400円・1週間程度）",
         lead="沖縄県は、位置指定道路の番号や指定日を調べるときは、まず現地のプレートを確認し、プレートがなければ各土木事務所の建築班の窓口で尋ねるよう案内しています。道路位置指定証明願を出すと、位置指定道路台帳の証明書を受け取れます。",
         body=["県建築指導課のページ（よくある質問）では、位置指定道路の証明書の発行には、県証紙で手数料400円が必要で、発行まで1週間程度かかるとされています。道路の形状や幅員を確かめたいときも、同じ証明の手続が案内されています。なお、那覇市・浦添市・沖縄市・宜野湾市・うるま市の道路は、土木事務所の窓口の案内から除かれているため、各市の担当窓口に確認が必要です。",
               "家の建築や土地の売買では、前面の道が建築基準法上の道路かどうか、位置指定道路ならいつ・どの形で指定されたかが、建てられるかどうかを左右します。現地の道の幅や形が指定時の図面と違っていることもあるため、計画や契約の前に証明書を取り寄せ、日程には発行までの期間を見込んでおくことをおすすめします。"],
         src=("沖縄県「Q5：1項5号道路（位置指定道路）」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1023167/1013372/1013375/1022660/1037413/1037696/1037701.html")),
    dict(id="gyoseishoshi-hou", date="2026-01-01", cat="seido",
         title="改正行政書士法が施行されました（令和8年1月1日）",
         lead="行政書士の使命・職責が法律に明記され、特定行政書士が代理できる不服申立ての範囲が広がりました。",
         body=["これまで特定行政書士が代理できる審査請求などは、行政書士が作成した書類による申請に限られていました。改正後は、行政書士が作成できる書類に関する許認可であれば、ご本人が自分で申請して不許可になった案件でも、審査請求などの代理ができます。",
               "また、行政書士でない者が、会費・手数料など名目を問わず報酬を受けて官公署に出す書類を作ることは禁止されていると明確にされ、法人にも罰則が及ぶ両罰規定が整いました。許認可の書類作成を外部に任せるときは、行政書士または弁護士に依頼してください。"],
         href="/#services", more="行政不服申立て代理（取扱業務）へ",
         src=("衆議院「行政書士法の一部を改正する法律案」要綱", "https://www.shugiin.go.jp/internet/itdb_gian.nsf/html/gian/honbun/youkou/g21705036.htm")),
    dict(id="chouseikuiki-hatazao-douro", date="2025-07-01", cat="kaisetsu",
         title="沖縄県の開発許可運用基準　旗竿状に並んだ敷地の専用通路を道路にする開発の運用方針（令和7年7月1日改訂）",
         lead="沖縄県の「都市計画法に基づく開発許可制度に関する運用基準」は、令和7年7月1日の改訂で、市街化調整区域のうち条例で指定された区域内で、旗竿状に開発された土地の専用通路を道路にする開発について、許可の要件を定めました。道路の延長は35メートル以内、各画地は150平方メートル以上などの条件があります。",
         body=["県の新旧対照表によると、市街化調整区域での開発道路の築造は、地区計画などで道路と位置づけられたもの、開発審査会提案基準第14号に適合するもの、都市計画法第34条第11号・第12号の条例で指定された区域内で運用方針に適合するもの、のいずれかに限って許可されます。運用方針の対象は、指定区域内で既に2以上の建築物が並び、それぞれの敷地が専用通路で道路に接している旗竿状の一団の土地です。主な要件として、既存の建築物と敷地が適法であること、道路に接する全ての画地について一括して開発許可を受けること、道路の延長が35メートル以内で「沖縄県道路位置指定技術基準」の道の基準以上であること、各画地が150平方メートル以上であること、道路部分と隣接地の所有者等の同意があること、その道路からさらに旗竿状の開発をしないこと、道路の管理の方法が確保されていること、農地法の許可が必要な場合はその見込みがあることなどが挙げられています。",
               "この新旧対照表には、過去3年以内に造成が行われた土地を宅地にする場合は造成前の地盤の高さを現況地盤高とする旨の記載や、開発区域が1ヘクタール以上（変更後に1ヘクタール以上となる場合を含む）の場合は許可申請・変更許可申請の前に河川課と協議する旨の記載もあります。また、申請図書の作成要領から、高さ2.0メートル以下の擁壁は安定計算のみでよいとする記載が削除されています。運用基準は令和8年10月1日にも盛土規制法に関する改訂が行われているため、最新の運用基準もあわせて確かめてください。",
               "市街化調整区域の指定区域内で、専用通路を道路にして奥の土地を活用したり、建替えを考えたりする場合は、隣接地の同意や画地の面積、農地の有無など、要件を一つずつ満たせるかを計画の早い段階で確かめることが大切です。この運用は条例による指定区域内の話で、県が開発許可の事務を行う区域のものです。市が事務を行う地域では、その市の基準を確かめてください。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県「都市計画法に基づく開発許可制度に関する運用基準 詳細」", "https://www.pref.okinawa.jp/machizukuri/kenchiku/1013447/1013452/1013453.html"),
         src2=("沖縄県「令和7年7月1日改訂 運用基準（該当部分抜粋）新旧対照表」（PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/013/453/sinnkyutaisyouhyou01.pdf")),
    dict(id="keitou-chikudenchi-kaihatsu", date="2025-04-08", cat="seido",
         title="系統用蓄電池は開発許可の対象になり得る――国土交通省が取扱いを通知（令和7年4月8日）",
         lead="国土交通省都市局都市計画課長は、危険物を含む系統用蓄電池のうち一定の事業用のものは、都市計画法の「第一種特定工作物」に当たり得るとする技術的助言を出しました。造成をともなって設置する場合は、開発許可が必要になることがあります。",
         body=["通知（令和7年4月8日付け国都計第7号）では、電気事業法の電気事業の用に供する電気工作物に当たらない系統用蓄電池（小売電気事業・特定卸供給事業の用に供するものは、電気事業の用に供するものに含めない扱い）で、都市計画法施行令に定める危険物を含むものは、危険物の貯蔵に供する工作物として第一種特定工作物に当たり得るとしています。市街化調整区域に設置する場合は、地域の実情に応じて審査基準を作るなどの運用が望ましいとされています。",
               "あわせて、蓄電池を入れる専用コンテナについては、平成25年の建築基準法の技術的助言が引用されています。最小限の空間しかなく、稼働中は無人で、重大な故障のとき以外は人が入らないものは建築物に当たらない扱いですが、複数を積み重ねる場合は建築物として扱うとされています。",
               "沖縄で農地や原野を造成して系統用蓄電池を置く計画を考える場合、土地の区画形質の変更をともなう場合は開発許可、土地が農地であれば農地転用の許可、規模によっては盛土規制法の許可や届出が関係します。事業の種類・危険物の有無・コンテナの置き方によって必要な手続が変わるため、土地を契約する前に、県または市町村の開発許可の窓口で扱いを確かめておくことをおすすめします。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("熊本県掲載「系統用蓄電池の開発許可制度上の取扱いについて（技術的助言）」国都計第7号（PDF）", "https://www.pref.kumamoto.jp/uploaded/life/236234_681943_misc.pdf"),
         src2=("千葉市「系統用蓄電池の開発許可制度上の取扱いについて」", "https://www.city.chiba.jp/toshi/kenchiku/takuchi/keitouyochikudenchi20250911.html")),
    dict(id="nouchihou-kaisei-2025", date="2025-04-01", cat="seido",
         title="農地転用の許可後の報告が法律上の条件に、原状回復命令に従わない場合の公表も（令和7年4月1日施行）",
         lead="令和6年の農地法等の改正で、農地転用の許可には、工事が終わるまで実施状況を報告する条件が必ず付くことになりました。違反転用で原状回復命令を受けた人が期限までに従わないときは、都道府県知事等がその旨や土地の地番を公表できるようになっています。",
         body=["改正後の農地法第4条第7項では、転用の許可は、農地を農地以外にする行為が完了するまでの間、その実施状況を農業委員会を経由して都道府県知事等に報告することなどの条件を付けてしなければならないとされました。改正前は「条件を付けてすることができる」という規定でした。第5条（権利の移動をともなう転用）の許可にも、同じ規定が準用されます。農林水産省の説明資料では、これまで事務処理要領にもとづき、工事が完了するまで許可の日から3か月後とその後1年ごとに進捗を、完了したときはその旨を報告する条件が付けられてきたことが紹介され、営農型太陽光発電などでの不適切な事案を背景に、許可条件の違反を厳しく問う必要があるとされています。",
               "また、改正後の第51条第3項では、違反転用者等が原状回復などの命令の期限までに正当な理由なく従わなかったときは、都道府県知事等がその旨と、命令に係る土地の地番その他必要な事項を公表することができるとされました。あわせて、農振法では、農用地区域から除外する要件に「地域計画の達成に支障を及ぼさないこと」が加わっています。",
               "農地転用は、許可が出たら終わりではありません。許可後に工事の進み具合や完了を報告しなかったり、許可と違う使い方をしたりすると、許可条件の違反として是正を求められることがあります。沖縄で資材置場・駐車場・太陽光発電所などの転用を計画するときは、許可後の報告まで含めた段取りを最初から組んでおくことをおすすめします。"],
         href="/nouchi-tenyou/", more="農地転用のページへ",
         src=("農林水産省「食料の安定供給のための農地の確保及びその有効な利用を図るための農業振興地域の整備に関する法律等の一部を改正する法律の概要」（PDF）", "https://www.maff.go.jp/j/keiei/koukai/attach/pdf/241017-10.pdf"),
         src2=("農林水産省 経営局・農村振興局「食料の安定供給のための農地の確保及びその有効な利用を図るための農業振興地域の整備に関する法律等の一部を改正する法律について」（令和6年8月、PDF）", "https://www.maff.go.jp/j/basiclaw/attach/pdf/240709-2-26.pdf")),
    dict(id="yaeyama-kaihatsu-kyoka", date="2024-01-11", cat="kaisetsu",
         title="石垣市は3,000㎡以上、竹富町・与那国町は1万㎡以上で開発許可が必要です（八重山土木事務所の案内）",
         lead="沖縄県八重山土木事務所は、石垣市では3,000平方メートル以上、竹富町・与那国町では10,000平方メートル以上の開発行為に知事の許可が必要だと案内しています。開発行為に当たる切土・盛土の目安として、区域が1,000平方メートル未満なら平均50cm以上、1,000平方メートル以上なら平均30cm以上という数字も示しています。",
         body=["八重山土木事務所の「開発許可」のページ（更新日2024年1月11日）によると、石垣市は区域区分が定められていない（線引きのない）都市計画区域なので、3,000平方メートル以上の開発行為に知事の許可が必要です。竹富町と与那国町は都市計画区域外のため、10,000平方メートル以上で許可が必要になります。一方、農林水産業用の建物、国・県の建物、公益上必要な建物のための開発などは許可が要りません。ただし、建築確認の申請のときに許可不要の証明を添付するよう求められることがあります。",
               "同じページでは、開発行為を「建築物の建築等に供する目的で行う土地の区画形質の変更」と説明しています。一団の土地を分けて宅地として分譲するような場合は「区画の変更」に当たりますが、単に分筆や合筆をするだけでは当たりません。「形質の変更」には、切土・盛土で土地の形を変えること、区域内に道路などの公共施設をつくること、宅地以外の土地を宅地にすることが挙げられています。開発行為に当たる切土・盛土の目安は、区域が1,000平方メートル未満なら平均50cm以上、1,000平方メートル以上なら平均30cm以上とされています。",
               "石垣市・竹富町・与那国町で、住宅や店舗、倉庫などのために土地を造成する場合は、まず面積と切土・盛土の高さを見て、開発許可がいるかどうかを確かめてください。許可がいらない規模でも、ページでは沖縄県県土保全条例、農地法、森林法などにも気をつけるよう求めています。造成の内容によっては盛土規制法の許可や届出が必要になることもあります。案内は要点をまとめたものなので、具体的な計画は八重山土木事務所（0980-82-2217）で確かめることをおすすめします。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県 八重山土木事務所「開発許可」", "https://www.pref.okinawa.jp/machizukuri/doboku/1013923/1022539/1013951/1013952.html")),
    dict(id="nanbu-chouseikuiki-kyoka", date="2024-01-11", cat="kaisetsu",
         title="市街化調整区域では造成をしなくても「許可不要証明」か建築の許可が必要です（南部土木事務所の案内）",
         lead="沖縄県南部土木事務所は、市街化調整区域では開発行為がない場合でも、許可不要証明または都市計画法第43条の新築等の許可が必要だと案内しています。建物の種類によって、窓口が南部土木事務所と県の建築指導課に分かれます。",
         body=["南部土木事務所建築班の「都市計画法」のページ（更新日2024年1月11日）では、市街化調整区域の許可等が建物の種類ごとに一覧になっています。たとえば、農林漁業に従事する人の住宅や農林漁業用の施設は「許可不要（証明書が必要）」で、窓口は南部土木事務所建築班です。自己用住宅の緩和区域（法第34条第11号・第12号）や日常生活に必要な店舗等（法第34条第1号）も南部土木事務所建築班が窓口です。一方、分家住宅や既存宅地など、開発審査会の提案基準による許可は県の建築指導課開発審査班が窓口とされています。",
               "開発行為がある場合の窓口は面積で分かれ、市街化区域では1,000平方メートル未満は手続不要、1,000平方メートル以上3,000平方メートル未満は南部土木事務所建築班、3,000平方メートル以上は県の建築指導課開発審査班とされています。増築や改築で窓口が分からない場合は南部土木事務所建築班に相談でき、登記簿謄本、建築確認・完了済証、開発許可証などの既存の建物の資料があると調整が進みやすいと書かれています。",
               "市街化調整区域の土地は、造成をしないから手続が要らない、とは限りません。家や倉庫を建てる・建て替える・増築するときは、まず許可の種類と窓口を確かめ、土地が農地であれば農地転用、農振農用地であれば農振除外も合わせて日程を組む必要があります。ページの更新日から時間がたっているため、手続の前に最新の取扱いを窓口で確認してください。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県 南部土木事務所「都市計画法」", "https://www.pref.okinawa.jp/machizukuri/doboku/1013804/1022516/1013837/1013860/1013865.html")),
    dict(id="okinawa-ichishitei-gijutsukijun", date="2023-04-01", cat="kaisetsu",
         title="沖縄県の道路位置指定技術基準　幅は4m以上、行き止まりは原則35mまで、勾配は12%以下（令和5年4月1日施行）",
         lead="沖縄県の「道路位置指定技術基準」は、位置指定を受ける道路の有効幅員を4m以上とし、両端を既存の道路につなぐことを原則としています。行き止まりの道路は条件付きで認められ、縦断勾配は12%以下とされています。",
         body=["この基準は令和5年4月1日に施行され、昭和57年3月の「沖縄県道路位置指定基準及び事務取扱要領」は廃止されました。基準では、有効幅員（実際に車両が通れる幅）は4m以上を確保し、道路は両端を既存の道路に接続するのが原則です。行き止まりの道路（袋路状道路）は、幅員などに応じた条件を満たす場合に限って認められます。幅員4m以上6m未満の場合は、延長35m以下とする例や、終端と起点から35m以内ごとに自動車の転回広場を設ける方法が図で示されています。既存の行き止まりの道路につなぐ場合は、既存の道路の幅員が6m以上か未満かで扱いが分かれ、6m未満の道路につなぐ例では、既存部分と新しい部分の延長を合わせて35m以下とされています。",
               "縦断勾配は12%以下で、原則として階段状にはできません。9%を超える場合は、アスファルト舗装にすべり止めの路面処理をするか、コンクリート舗装に目荒らしなどの処理をする必要があります。側溝は、少なくとも片側を蓋付きのU字側溝とし、両側に設ける場合は片側をL字側溝にできます。角地には、隅をはさむ2辺がそれぞれ2mの二等辺三角形の隅切りを設けます。内角が60度以下の鋭角の場合は、三角形の底辺が2m以上となるようにします。このほか、戸建住宅の1区画の面積は100平方メートル以上とされています。",
               "宅地の分譲や奥まった土地の活用のために道路をつくる計画では、道路の延長、転回広場、隅切り、勾配のとり方によって、残る宅地の面積や区画の数が変わります。土地を買う前や区割りを決める前に、この基準で道路の形が成り立つかを確かめておくことが大切です。浦添市やうるま市のように市が独自の要領や手続を定めている地域もあるため、実際の計画は土地のある市町村や土木事務所の窓口で確かめてください。"],
         href="/kaihatsu-kyoka/", more="開発許可のページへ",
         src=("沖縄県「沖縄県道路位置指定技術基準」（令和5年4月1日施行、PDF）", "https://www.pref.okinawa.jp/_res/projects/default_project/_page_/001/013/418/230401douroitisiteigijutukijun.pdf")),
    dict(id="urasoe-douro-ichishitei", date="2023-04-01", cat="kaisetsu",
         title="浦添市の道路位置指定　代理人・図面の作成者や、農地・里道がある場合の添付書類が要領で定められています",
         lead="浦添市の「道路位置指定基準及び事務処理要領」（令和5年4月1日）では、申請の代理人と図面の作成者を建築士・測量士・土地家屋調査士としています。道路予定地に農地や里道・水路などの公有地がある場合は、転用許可書や管理者の承諾書も求められます。",
         body=["要領では、申請前に市長との事前協議が必要とされ、関係権利者の承諾書には申請前6か月以内に発行された印鑑登録証明書を、登記簿謄本も6か月以内のものを添付することになっています。道路に隣接する土地・建物の権利者と、接続する既存道路の道路管理者の同意書も必要です。技術基準としては、有効幅員4m以上、縦断勾配12%以下、側溝などの排水施設の設置などが定められています。",
               "道路の敷地に農地が含まれる場合は、農地法の転用許可書・現況証明書・非農地証明書のいずれかが必要図書に挙げられています。里道・道路敷・水路敷などの公有地を含む場合は、その管理者の承諾書が必要です。",
               "宅地の分譲や奥まった土地への建築のために道路をつくる計画では、道路位置指定の前に農地転用や公有地の手続が必要になることがあり、全体の日程に影響します。道路位置指定の取扱いは、浦添市・那覇市・うるま市など市ごと、また県の土木事務所の管轄ごとに基準が異なるため、土地のある地域の基準で確かめてください。"],
         href="/nouchi-tenyou/", more="農地転用のページへ",
         src=("浦添市「浦添市道路位置指定基準及び事務処理要領」（PDF）", "https://www.city.urasoe.lg.jp/doc/609e71193d59ae2434bfd95d/file_contents/shiteikijun_yoryo.pdf")),
]

e = html.escape


def jdate(d):
    y, m, dd = d.split("-")
    return f"{y}.{m}.{dd}"


def chip(cat):
    return f'<span class="tchip c-{cat}">{CATS[cat]}</span>'


def endattr(t):
    return ' data-end="%s"' % t["end"] if t.get("end") else ""


def href_of(t):
    return t.get("href") if t["cat"] in ("kaisetsu", "oshirase") and t.get("href") else f"/topics/{t['id']}/"


SITE = "https://sanri-gyousei.com"


def top_section(kotoba=""):
    f, rest = TOPICS[0], TOPICS[1:6]
    rows = "\n".join(
        f'      <li><a href="{href_of(t)}" data-date="{t["date"]}"{endattr(t)}>'
        f'<span class="tmeta"><time datetime="{t["date"]}">{jdate(t["date"])}</time>{chip(t["cat"])}</span><span class="tt">{e(t["title"])}</span></a></li>'
        for t in rest)
    return f'''<!--TOPICS-->
<section class="band topics" id="topics" aria-labelledby="h-topics">
  <div class="wrap">
    <div class="thead"><h2 id="h-topics">トピックス</h2><a class="tall" href="/topics/">一覧を見る</a></div>
    <p class="lead">法改正や受付期限、手続きの解説など、土地と事業の手続きに関わる新しい情報をお知らせします。</p>
    <div class="tgrid">
      <a class="tfeat" href="{href_of(f)}" data-date="{f["date"]}">
        <span class="tmeta"><time datetime="{f["date"]}">{jdate(f["date"])}</time>{chip(f["cat"])}</span>
        <span class="tft">{e(f["title"])}</span>
        <span class="tfl">{e(f["lead"])}</span>
        <span class="tgo">続きを読む</span>
      </a>
      <div class="tright">
      <ul class="tlist">
{rows}
      </ul>
{kotoba}
      </div>
    </div>
  </div>
</section>
<!--/TOPICS-->'''


def topics_body():
    filt = "".join(f'<button type="button" data-f="{k}">{v}</button>' for k, v in CATS.items())
    arts = []
    for t in TOPICS:
        body = "".join(f"<p>{e(p)}</p>" for p in t["body"])
        links = []
        if t.get("href"):
            links.append(f'<a class="btn p sm" href="{t["href"]}">{e(t["more"])}</a>')
        srcs = "".join(f'<span class="src">出典：<a href="{s[1]}" target="_blank" rel="noopener">{e(s[0])}</a></span>'
                       for s in (t.get("src"), t.get("src2")) if s)
        arts.append(f'''    <article class="tart" id="{t["id"]}" data-cat="{t["cat"]}" data-date="{t["date"]}">
      <p class="tmeta"><time datetime="{t["date"]}">{jdate(t["date"])}</time>{chip(t["cat"])}</p>
      <h2><a href="/topics/{t["id"]}/">{e(t["title"])}</a></h2>
      <p class="tl">{e(t["lead"])}</p>
      {body}
      {"".join(links)}{srcs}
    </article>''')
    return f'''<main id="top">
<section class="phero">
  <div class="wrap">
    <p class="crumb"><a href="/">トップ</a> ／ トピックス</p>
    <h1>トピックス</h1>
    <p class="sub">法改正、受付期限、手続きの解説など、沖縄の土地と事業の手続きに関わる情報をまとめています。個別の案件にどう影響するかは、所在地と計画の内容をうかがってお答えします。</p>
  </div>
</section>
<section class="band">
  <div class="wrap narrow">
    <div class="tfilter" role="group" aria-label="種類でしぼりこむ"><button type="button" data-f="" aria-pressed="true">すべて</button>{filt}</div>
{chr(10).join(arts)}
    <p class="note">掲載日時点の情報です。制度や運用は変わることがあるため、手続きの前に最新の情報を確認します。</p>
  </div>
</section>
<section class="band cta2">
  <div class="wrap narrow">
    <h2>ご相談・お見積りのご依頼</h2>
    <p>トピックスの内容がご自身の土地や事業に関係するかどうか、所在地と計画をお知らせいただければ確認します。報酬額と実費は、事前にお見積りします。</p>
    <div class="btns"><a class="btn p" href="/#contact">お問い合わせフォームへ</a><a class="btn g" href="tel:09018732786">090-1873-2786</a></div>
  </div>
</section>
</main>'''


TOPICS_CSS = '''
/* トピックス */
.topics{background:var(--bg);border-bottom:1px solid var(--line)}
.thead{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap}
.tall{font-weight:700;text-decoration:none;color:var(--tile);white-space:nowrap}.tall:hover{text-decoration:underline}
.tgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(18px,3vw,36px);margin-top:28px;align-items:start}
.tright{display:flex;flex-direction:column;gap:18px}
.tfeat{position:relative;display:flex;flex-direction:column;gap:12px;padding:clamp(24px,3vw,36px);border-radius:14px;text-decoration:none;color:#fff;overflow:hidden;
background:linear-gradient(135deg,#0d4a55 0%,#0a3a43 60%,#123f3a 100%);box-shadow:0 10px 30px rgba(10,58,67,.25);transition:transform .2s,box-shadow .2s}
.tfeat::after{content:"";position:absolute;right:-60px;bottom:-60px;width:220px;height:220px;border-radius:50%;border:28px solid rgba(201,69,42,.35)}
.tfeat::before{content:"";position:absolute;right:30px;top:-40px;width:120px;height:120px;border-radius:50%;border:2px dashed rgba(255,255,255,.18)}
.tfeat:hover{transform:translateY(-3px);box-shadow:0 16px 36px rgba(10,58,67,.32)}
.tfeat time{color:#b9d0d1}
.tft{position:relative;z-index:1;font-family:"Shippori Mincho B1",serif;font-weight:800;font-size:clamp(22px,2.6vw,28px);line-height:1.4}
.tfl{position:relative;z-index:1;color:#d3e3e4;font-size:15px}
.tgo{position:relative;z-index:1;margin-top:auto;font-weight:700;color:#f6b6a3}
.tmeta{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0;position:relative;z-index:1}
.tmeta time,.tlist time{font-variant-numeric:tabular-nums;font-size:14px}
.tchip{display:inline-block;border-radius:999px;padding:1px 12px;font-size:13px;font-weight:700;line-height:1.8;white-space:nowrap}
.c-seido{background:var(--tile);color:#fff}.c-kigen{background:#e0b32e;color:#1d1a0c}.c-kaisetsu{background:#287a6b;color:#fff}.c-oshirase{background:#5f7377;color:#fff}
.tnew{display:inline-block;background:#f5e400;color:#1d1a0c;border-radius:4px;padding:0 7px;font-size:12px;font-weight:800;margin-left:2px}
.tlist{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}
.tlist a{display:grid;grid-template-columns:15em minmax(0,1fr);align-items:baseline;gap:6px 14px;padding:16px 28px 16px 4px;border-bottom:1px solid var(--line);text-decoration:none;position:relative;transition:background .15s}
.tlist a::after{content:"→";position:absolute;right:6px;top:50%;transform:translateY(-50%);color:var(--tile);font-weight:700;transition:transform .15s}
.tlist a:hover{background:var(--sand)}.tlist a:hover::after{transform:translate(4px,-50%)}
.tlist time{color:var(--mute)}.tlist .tmeta{gap:8px;flex-wrap:nowrap}.tlist .tnew{margin-left:0}
.tt{font-weight:500}
.tleft{display:inline-block;color:var(--tile);font-weight:700;font-size:13px;margin-left:6px;white-space:nowrap}
@media(max-width:860px){.tgrid{grid-template-columns:1fr}}
@media(max-width:560px){.tlist a{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.tfeat,.tlist a,.tlist a::after{transition:none}.tfeat:hover{transform:none}}
/* 一覧ページ */
.tfilter{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}
.tfilter button{min-height:40px;font-size:14px;padding:0 16px;border-radius:999px;background:var(--bg);color:var(--ink);border:1px solid var(--line)}
.tfilter button[aria-pressed=true]{background:var(--sea);color:#fff;border-color:var(--sea)}
.tart{border:1px solid var(--line);border-radius:12px;padding:24px 26px;margin-bottom:20px;scroll-margin-top:84px}
.tart h2{font-size:clamp(21px,2.6vw,26px);margin:10px 0 10px}.tart h2 a{color:inherit;text-decoration:none}.tart h2 a:hover{text-decoration:underline}
.tback{display:flex;gap:12px;flex-wrap:wrap;margin:8px 0 28px}.trel{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}.trel li{border-bottom:1px solid var(--line)}.trel a{display:block;padding:12px 4px;text-decoration:none}.trel a:hover{background:var(--sand)}.trel time{color:var(--mute);font-size:14px;margin-right:10px}
.tart p{margin:0 0 10px}.tart .tl{font-weight:500}
.tart:target{box-shadow:0 0 0 3px rgba(201,69,42,.35)}
.btn.sm{min-height:42px;font-size:15px;padding:0 18px;margin-top:6px}
'''

NEW_JS = '''<script>
(()=>{const now=Date.now();document.querySelectorAll('[data-date]').forEach(a=>{
const d=Date.parse(a.dataset.date+'T00:00:00+09:00');
const m=a.querySelector('.tmeta')||a;const t=m.querySelector('time');
if(now-d<14*864e5&&now>=d&&t){const s=document.createElement('span');s.className='tnew';s.textContent='新着';t.after(s)}
if(a.dataset.end){const e=Date.parse(a.dataset.end);const tt=a.querySelector('.tt');
if(now>e){a.closest('li')&&a.closest('li').remove()}else if(tt){const l=document.createElement('span');l.className='tleft';l.textContent='締切まであと'+Math.ceil((e-now)/864e5)+'日';tt.append(l)}}});
const f=document.querySelector('.tfilter');if(f){f.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;
f.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('.tart').forEach(a=>{a.hidden=!!b.dataset.f&&a.dataset.cat!==b.dataset.f})})}})();
</script>'''


def put_css(s, mark="/* トピックス */"):
    if mark in s:
        a = s.index(mark); b = s.index("</style>")
        return s[:a] + TOPICS_CSS.strip() + "\n" + s[b:]
    b = s.index("</style>")
    return s[:b] + TOPICS_CSS + s[b:]


def put_js(s):
    s = re.sub(r'<script>\n\(\(\)=>\{const now=Date\.now\(\);document\.querySelectorAll\(\'\[data-date\]\'\).*?</script>\n?', "", s, flags=re.S)
    i = s.rindex("</body>")
    return s[:i] + NEW_JS + "\n" + s[i:]


def jsonld(obj):
    import json
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                                for i, (n, u) in enumerate(items)]}


def put_ld(s, blocks):
    # <!--LD-->〜<!--/LD--> の間を差し替える（なければ </head> の前に入れる）
    ld = "<!--LD-->" + "".join(blocks) + "<!--/LD-->"
    if "<!--LD-->" in s:
        return re.sub(r"<!--LD-->.*?<!--/LD-->", lambda m: ld, s, flags=re.S)
    i = s.index("</head>")
    return s[:i] + ld + "\n" + s[i:]


def set_meta(s, title, desc, url, ogtype):
    a = html.escape
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{a(title)}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{a(desc)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
    s = re.sub(r'<meta property="og:type" content="[^"]*">', f'<meta property="og:type" content="{ogtype}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{a(title)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{a(desc)}">', s, count=1)
    return s


def short(txt, n=118):
    return txt if len(txt) <= n else txt[:n - 1] + "…"


def article_main(t):
    body = "".join(f"<p>{e(p)}</p>" for p in t["body"])
    links = f'<a class="btn p sm" href="{t["href"]}">{e(t["more"])}</a>' if t.get("href") else ""
    srcs = "".join(f'<span class="src">出典：<a href="{s[1]}" target="_blank" rel="noopener">{e(s[0])}</a></span>'
                   for s in (t.get("src"), t.get("src2")) if s)
    rel = "".join(f'<li><a href="/topics/{r["id"]}/"><time datetime="{r["date"]}">{jdate(r["date"])}</time>{e(r["title"])}</a></li>'
                  for r in [x for x in TOPICS if x["id"] != t["id"]][:4])
    return f'''<main id="top">
<section class="phero">
  <div class="wrap narrow">
    <p class="crumb"><a href="/">トップ</a> ／ <a href="/topics/">トピックス</a> ／ {e(short(t["title"], 24))}</p>
    <h1>{e(t["title"])}</h1>
  </div>
</section>
<section class="band">
  <div class="wrap narrow">
    <article class="tart" data-cat="{t["cat"]}" data-date="{t["date"]}">
      <p class="tmeta"><time datetime="{t["date"]}">{jdate(t["date"])}</time>{chip(t["cat"])}</p>
      <p class="tl">{e(t["lead"])}</p>
      {body}
      {links}{srcs}
    </article>
    <p class="note">掲載日時点の情報です。制度や運用は変わることがあるため、手続きの前に最新の情報を確認します。</p>
    <div class="tback"><a class="tall" href="/topics/">トピックス一覧へ戻る</a></div>
    <h2>ほかのトピックス</h2>
    <ul class="trel">{rel}</ul>
  </div>
</section>
<section class="band cta2">
  <div class="wrap narrow">
    <h2>ご相談・お見積りのご依頼</h2>
    <p>この内容がご自身の土地や事業に関係するかどうか、所在地と計画をお知らせいただければ確認します。報酬額と実費は、事前にお見積りします。</p>
    <div class="btns"><a class="btn p" href="/#contact">お問い合わせフォームへ</a><a class="btn g" href="tel:09018732786">090-1873-2786</a></div>
  </div>
</section>
</main>'''


def article_ld(t):
    url = f"{SITE}/topics/{t['id']}/"
    return [jsonld({"@context": "https://schema.org", "@type": "Article", "headline": t["title"][:110],
                    "description": t["lead"], "datePublished": t["date"] + "T09:00:00+09:00",
                    "dateModified": t["date"] + "T09:00:00+09:00", "inLanguage": "ja",
                    "mainEntityOfPage": url, "image": SITE + "/og.jpg",
                    "author": {"@type": "Organization", "name": "Sanri行政書士事務所", "url": SITE + "/"},
                    "publisher": {"@type": "Organization", "name": "Sanri行政書士事務所", "url": SITE + "/"}}),
            jsonld(crumbs([("トップ", "/"), ("トピックス", "/topics/"), (t["title"], f"/topics/{t['id']}/")]))]


def write_articles(base):
    keep = set()
    for t in TOPICS:
        keep.add(t["id"])
        s = set_meta(base, f'{t["title"]}｜Sanri行政書士事務所', short(t["lead"]),
                     f"{SITE}/topics/{t['id']}/", "article")
        i = s.index("<main"); j = s.index("</main>") + 7
        s = put_ld(s[:i] + article_main(t) + s[j:], article_ld(t))
        d = ROOT / "public/topics" / t["id"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(s)
    # TOPICS から消えた記事のページを片づける
    for d in (ROOT / "public/topics").iterdir():
        if d.is_dir() and d.name not in keep and (d / "index.html").exists():
            (d / "index.html").unlink(); d.rmdir()


def update_sitemap():
    p = ROOT / "public/sitemap.xml"
    s = p.read_text()
    rows = "".join(f"  <url>\n    <loc>{SITE}/topics/{t['id']}/</loc>\n    <lastmod>{t['date']}</lastmod>\n  </url>\n" for t in TOPICS)
    block = "  <!--TOPICS-->\n" + rows + "  <!--/TOPICS-->\n"
    if "<!--TOPICS-->" in s:
        s = re.sub(r"  <!--TOPICS-->\n.*?  <!--/TOPICS-->\n", lambda m: block, s, flags=re.S)
    else:
        i = s.index("</urlset>"); s = s[:i] + block + s[i:]
    p.write_text(s)


def main():
    # トップページ
    p = ROOT / "public/index.html"
    s = p.read_text()
    km = re.search(r"<!--KOTOBA-->.*?<!--/KOTOBA-->", s, flags=re.S)
    kotoba = km.group(0) if km else "<!--KOTOBA--><!--/KOTOBA-->"
    if km:
        s = s[:km.start()] + s[km.end():]
    sec = top_section(kotoba)
    if "<!--TOPICS-->" in s:
        s = re.sub(r"<!--TOPICS-->.*?<!--/TOPICS-->", lambda m: sec, s, flags=re.S)
    else:
        k = s.index('<section class="band strong"')
        s = s[:k] + sec + "\n\n" + s[k:]
    s = put_js(put_css(s))
    p.write_text(s)

    # 一覧ページ（太陽光ページをひな形にする）
    body = topics_body()
    (ROOT / "src/topics.body.html").write_text(body + "\n")
    tp = ROOT / "public/topics/index.html"
    base = tp.read_text() if tp.exists() else (ROOT / "public/saiene-shuchi/index.html").read_text()
    i = base.index("<main"); j = base.index("</main>") + 7
    t = base[:i] + body + base[j:]
    if not tp.exists():
        t = re.sub(r"<title>.*?</title>", "<title>トピックス｜沖縄・糸満のSanri行政書士事務所</title>", t)
        t = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="法改正、受付期限、手続きの解説など、沖縄の土地と事業の手続き（農地転用・農振除外・開発許可・盛土規制法・太陽光の事前周知措置・行政書士法）に関わる情報をお知らせします。">', t)
        t = t.replace("https://sanri-gyousei.com/saiene-shuchi/", "https://sanri-gyousei.com/topics/")
        t = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="トピックス｜Sanri行政書士事務所">', t)
        t = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="沖縄の土地と事業の手続きに関わる法改正・受付期限・解説をお知らせします。">', t)
        t = t.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    t = put_js(put_css(t))
    t = put_ld(t, [jsonld(crumbs([("トップ", "/"), ("トピックス", "/topics/")]))])
    tp.parent.mkdir(exist_ok=True)
    tp.write_text(t)

    # 記事ごとのページ（/topics/<id>/）とサイトマップ
    write_articles(t)
    update_sitemap()
    print("ok", len(TOPICS))


if __name__ == "__main__":
    main()
