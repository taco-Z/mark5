// JavaScript Document

//++++++++++++++++++++++++++++++++++++++++++++++++++++++*
// タブ
//++++++++++++++++++++++++++++++++++++++++++++++++++++++*
//
//　■Muu
//　・MULE_VALENTINE
//　http://mule-valentine.chu.jp/
//　ver1.0 2011/06/02
//　
//++++++++++++++++++++++++++++++++++++++++++++++++++++++*

//++++++++++++++++++++++++++++++++++++++++++++++++++++++*
// メイン部
//++++++++++++++++++++++++++++++++++++++++++++++++++++++*

(function() {
	if (document.getElementById('tabNav')){
		
		var tabNav = document.getElementById('tabNav');
		var tabNav_li = tabNav.childNodes;
		var tabNav_a = tabNav.getElementsByTagName('A');
		
		// リンクを無効化
		for (i = 0, len = tabNav_a.length; i < len; i++){
			tabNav_a[i].onclick = function(){
				return false;
			};
		};
		
		// タブボタン
		for (i = 0, len = tabNav_li.length; i < len; i++){
			if (tabNav_li[i].tagName == 'LI'){
				tabNav_li[i].onclick = function(){
					
					// class="tabParent"の継承
					for (j = 0, len2 = tabNav_li.length; j < len2; j++){
						if (tabNav_li[j] == this){
							this.className = 'tabParent';
						}else if (tabNav_li[j].tagName == 'LI' && tabNav_li[j].className == 'tabParent'){
							tabNav_li[j].className = '';
						};
					};
					
					// コンテンツの入れ替え
					var tabNav_liA = this.childNodes;
					for (j = 0, len2 = tabNav_liA.length; j < len2; j++){
						if (tabNav_liA[j].tagName == 'A'){
							for (h = 0, len3 = tabArticle_li.length; h < len3; h++){
								if (tabArticle_li[h].tagName == 'LI'){
									tabArticle_li[h].style.display = 'none';
									if (tabNav_liA[j].href.match(tabArticle_li[h].id)){
										var id = tabArticle_li[h].id;
										document.getElementById(id).style.display = 'block';
									};
								};
							};
						};
					};
				};
			};
		};
		
		// タブコンテンツ
		var tabArticle = document.getElementById('tabArticle');
		var tabArticle_li = tabArticle.childNodes;
		var tabCheck = 1;
		for (i = 0, len = tabArticle_li.length; i < len; i++){
			if (tabArticle_li[i].tagName == 'LI'){
				if (tabCheck == 0){
					tabArticle_li[i].style.display = 'none';
				}else {
					tabArticle_li[i].style.display = 'block';
					tabCheck = tabCheck - 1;
				};
			};
		};
	};

})();
