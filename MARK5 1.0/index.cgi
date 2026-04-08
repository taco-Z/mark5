#!/usr/local/bin/perl

### MARK 5 v0.2β (2013/08)
### copyright(c)Turbo Works
### http://turbo-works.com/
### wizard@turbo-works.com

$ver = '0.2β';

### [注意]
### 1.このシステムの設置に関しての説明はTurbo Worksのウェブサイトをご覧下さい。
### 2.フッター部を含むシステム内のTrubo Worksのクレジットを削除しないで下さい。
### 3.転売等を行わないようお願いします。改造したものに対しても認めていません。
### 4.このシステムを商用利用する場合は商用利用登録と登録料の支払いをして下さい。
### 5.このシステムを使用したいかなる損害に対してもTurbo Worksは一切の責任を負いません。



require './lib/cgi-lib.pl';
require './lib/Jcode.pm';
require './lib/mimew.pl';
require './lib/twlauncher5.pl';


foreach(split(/; */, $ENV{'HTTP_COOKIE'})) {
($sum, $prm) = split(/=/, $_);
if($sum eq "uid"){$uid = $prm}
if($sum eq "pr_mode"){$pr_mode = $prm}
}

&ReadParse;
$order = $in{'order'};
$ch_mode = $in{'pr_mode'};


$user_location = "./dat/user.cgi";
if(-e "$user_location"){
open(DAT, $user_location);
$user_data = <DAT>;
if($user_data eq ""){&operation;exit;}
}
else{&operation;exit;}


&agent_check;
&read_data;
&form_menu;
if($order eq "" or $order eq "index"){&form_index}
elsif($order eq "article"){&form_article}
elsif($order eq "focus"){&form_focus}
elsif($order eq "shop" and $shop_sw == 1 and $paypal_id ne ""){&form_shop}
elsif($order eq "shop_focus" and $shop_sw == 1 and $paypal_id ne ""){&form_shop_focus}
elsif($order eq "cart" and $shop_sw == 1 and $paypal_id ne ""){&form_cart}
else{&form_index}
&output;



sub agent_check{


$log_time = time;
$log_agent = $ENV{'HTTP_USER_AGENT'};
$log_ip = $ENV{'REMOTE_ADDR'};
$log_host = gethostbyaddr(pack("C4", split('\$.', $log_ip)), 2) || $log_ip;
$log_langage = $ENV{'HTTP_ACCEPT_LANGUAGE'};
$log_line = "$log_time==$log_agent==$log_ip==$log_host==$log_langage==$ip_user\n";

if($pr_mode eq ""){
if($log_agent =~ /iPod|iPhone|Android|BlackBerry|webOS|Windows Phone OS/i){$pr_mode = 'smart'}
else{$pr_mode = 'pc'}
print "Set-Cookie: pr_mode=$pr_mode; path=/;\n";
}

if($ch_mode ne ""){
$pr_mode = $ch_mode;
print "Set-Cookie: pr_mode=$pr_mode; path=/;\n";
}


if($pr_mode eq "smart"){
$twlauncher5::print_mode = 'smart';
}

elsif($pr_mode eq "pc"){
$twlauncher5::print_mode = 'pc';
}


}




sub read_data{

%user_name;

$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
chomp;
($user_id,$rank,$user,$pwd) = split(/==/, $_);
$user =~ s/<equal>/=/g;
$user_name{$user_id} = $user;
}


%word;

if(-e "./dat/lang_set.cgi"){$dat_location = "./dat/lang_set.cgi"; $lang_mode=$word{lang};}
elsif(-e "./dat/lang_set_en.cgi"){$dat_location = "./dat/lang_set_en.cgi"; $lang_mode="en";}
elsif(-e "./dat/lang_set_jp.cgi"){$dat_location = "./dat/lang_set_jp.cgi"; $lang_mode="jp";}

open(DAT, $dat_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$word{$sub} = $prm;
}
$twlauncher5::lang_mode = $lang_mode;
$twlauncher5::desktop = qq|[$word{desktop}]|;
$twlauncher5::smart = qq|[$word{smart}]|;


$ini_location = "./dat/ini.cgi";
open(DAT, $ini_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g; #"

if($sub eq "site_title"){$site_title = $prm}
elsif($sub eq "number_miniart"){$number_miniart = $prm}
elsif($sub eq "tag_sw"){$tag_sw = $prm}
elsif($sub eq "tag_title"){$tag_title = $prm}
elsif($sub eq "shop_sw"){$shop_sw = $prm}
elsif($sub eq "shop_title"){$shop_title = $prm}
elsif($sub eq "paypal_id"){$paypal_id = $prm}
elsif($sub eq "news_sw"){$news_sw = $prm}
elsif($sub eq "rank_sw"){$rank_sw = $prm}
}
close(DAT);


$site_url = "http://$ENV{SERVER_NAME}$ENV{SCRIPT_NAME}";
$site_url =~ s#[^/]+$##;


if($shop_sw  == 1){

if($uid eq ""){
$uid1 = time;
$uid2 = int(rand(999));
$uid = "$uid1\_$uid2"
}
else{
($birth,$rand_id) = split(/_/, $uid);
$now = time;
if($birth < $now-43200){
$uid1 = time;
$uid2 = int(rand(999));
$uid = "$uid1\_$uid2"
}
}

print "Set-Cookie: uid=$uid; path=/;\n";
}


$extra_location = "./dat/extra.cgi";
open(DAT, $extra_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/<return>/\n/g;

if($sub eq "left_top"){$twlauncher5::left_top = $prm}
elsif($sub eq "left_bottom"){$twlauncher5::left_bottom = $prm}
elsif($sub eq "center_top"){$twlauncher5::center_top = $prm}
elsif($sub eq "center_bottom"){$twlauncher5::center_bottom = $prm}
elsif($sub eq "right_top"){$twlauncher5::right_top = $prm}
elsif($sub eq "right_bottom"){$twlauncher5::right_bottom = $prm}
elsif($sub eq "smart_top"){$twlauncher5::smart_top = $prm}
elsif($sub eq "smart_bottom"){$twlauncher5::smart_bottom = $prm}
}
close(DAT);


$meta_location = "./dat/meta.cgi";
open(DAT, $meta_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/<return>/\n/g;

if($sub eq "meta_data"){$meta_data = $prm}
elsif($sub eq "s_meta_data"){$s_meta_data = $prm}
}

if($print_mode eq "smart"){push(@meta_lines, $s_meta_data)}
else{push(@meta_lines, $meta_data)}


$scripts = <<END;
<div id="fb-root"></div>
<script>(function(d, s, id) {
  var js, fjs = d.getElementsByTagName(s)[0];
  if (d.getElementById(id)) return;
  js = d.createElement(s); js.id = id;
  js.src = "//connect.facebook.net/$word{facebook_country_code}/all.js#xfbml=1";
  fjs.parentNode.insertBefore(js, fjs);
}(document, 'script', 'facebook-jssdk'));</script>
<script type="text/javascript" src="https://apis.google.com/js/plusone.js"></script>
<script src="http://www.google.com/jsapi"></script>
<script>google.load("jquery", "1");</script>
<script type="text/javascript" src="./lib/footerFixed.js"></script>
END
push(@meta_lines, $scripts);

$twlauncher5::meta = "@meta_lines";


$dat_location = "./dat/handf.cgi";
open(DAT, $dat_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/<return>/\n/g;
if($sub eq "head_source" and $prm ne ""){$twlauncher5::head_source = $prm}
elsif($sub eq "foot_source" and $prm ne ""){$twlauncher5::foot_source = $prm}
elsif($sub eq "shead_source" and $prm ne ""){$twlauncher5::shead_source = $prm}
elsif($sub eq "sfoot_source" and $prm ne ""){$twlauncher5::sfoot_source = $prm}
}
close(DAT);


%ar_titles = ();
%ar_admit = ();
%tags = ();
$article_location = "./dat/article.cgi";
open(DAT, $article_location);
@article_data = <DAT>;
foreach(@article_data){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$ar_titles{"$id"} = $title;
$ar_cat{"$id"} = $cat_id;
$ar_admit{"$id"} = $admit;
if($admit == 1){
@tags = split(/,/, $tags);
push(@tag_list, @tags);
}
}
close(DAT);

@article_data = reverse sort { (split(/==/,$a))[0] <=> (split(/==/,$b))[0] } @article_data;

$cnt = 0;
foreach(@article_data){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);

if($admit == 1){
$ar_new = qq|<li><a href="./index.cgi?order=focus&tar=$id">$title</a></li>|;
push(@ar_news, $ar_new);
$cnt++;
}
if($cnt >= 10){last;}
}



$article_log_location = "./dat/article_log.cgi";
open(DAT, $article_log_location);
@article_log = <DAT>;
close(DAT);

@article_log = reverse sort { (split(/==/,$a))[1] <=> (split(/==/,$b))[1] } @article_log;

$cnt = 0;
foreach(@article_log){
($log_id,$log_cnt) = split(/==/, $_);
if($ar_titles{"$log_id"} ne "" and $ar_admit{"$log_id"} == 1){
$chart_line = qq|<li><a href="./index.cgi?order=focus&tar=$log_id">$ar_titles{"$log_id"}</a></li>|;
push(@article_chart, $chart_line);
$cnt++;
}
if($cnt >= 10){last;}
}



%shop_tags = ();
$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
@article_data = <DAT>;
foreach(@article_data){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
$ar_admit{"$id"} = $admit;
if($admit == 1){
@shop_tags = split(/,/, $tags);
push(@shop_tag_list, @shop_tags);
}
}
close(DAT);



}



sub form_menu{

if($tag_sw == 1){
%tags = ();
foreach(@tag_list){
$tags{$_} = $_;
}
foreach(keys(%tags)){
$tag_esc = $_;
$tag_esc =~ s/(\W)/'%' . unpack('H2', $1)/eg;
$contents_line = qq|<li><a href="./index.cgi?order=article&tag=$tag_esc">$_</a></li>|;
push(@contents, $contents_line);
}

$body = <<END;
<ul>
@contents
</ul>
END
$twlauncher5::fds_title = $tag_title;
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}


if($shop_sw == 1 and $paypal_id ne ""){
%shop_tags = ();
foreach(@shop_tag_list){
$shop_tags{$_} = $_;
}
foreach(keys(%shop_tags)){
$tag_esc = $_;
$tag_esc =~ s/(\W)/'%' . unpack('H2', $1)/eg;
$shop_line = qq|<li><a href="./index.cgi?order=shop&tag=$tag_esc">$_</a></li>|;
push(@shop_contents, $shop_line);
}


$body = <<END;
<div align="center" style="padding: 3px">
<input type="image" src="img/def/cart_bt.png" onclick="location.href='./index.cgi?order=cart'">
</div>
<ul>
@shop_contents
</ul>
END
$twlauncher5::fds_title = $shop_title;
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}



if($news_sw == 1){
$body = <<END;
<ul>
@ar_news
</ul>
END
$twlauncher5::fds_title = $word{menu_newest};
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}


if($rank_sw == 1){
$body = <<END;
<ul>
@article_chart
</ul>
END
$twlauncher5::fds_title = $word{menu_popular};
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}


}



sub form_index{

$log_data = "./dat/access_log.cgi";
open (DAT, ">>$log_data");
print  DAT $log_line;
close (DAT);



$index_location = "./dat/index.cgi";
open(DAT, $index_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
if($sub eq "title"){$title = $prm}
elsif($sub eq "body"){$body = $prm}
elsif($sub eq "index_sw"){$index_sw = $prm}
}
close(DAT);

$twitter_pr=qq|<a href="https://twitter.com/share" class="twitter-share-button" data-url="$site_url" data-text="$title" data-count="none">Tweet</a><script>!function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src="//platform.twitter.com/widgets.js";fjs.parentNode.insertBefore(js,fjs);}}(document,"script","twitter-wjs");</script>|;
$facebook_pr=qq|<div class="fb-like" data-href="$site_url" data-send="false" data-layout="button_count" data-width="100" data-show-faces="true"></div>|;
$googlepo_pr=qq|<g:plusone size="medium" href="$site_url\index.cgi"></g:plusone>|;
$sns_buttons = "$twitter_pr $facebook_pr $googlepo_pr";

$twlauncher5::fds_title = $title;
$twlauncher5::fds_body = $body;
$twlauncher5::fds_sns = $sns_buttons;
$twlauncher5::fds_col = 'content';
twlauncher5::unshift_window();

if($index_sw == 1){
&form_article;
}

$location = $word{menu_home};
}



sub form_article{

$page = $in{'page'};
$tag = $in{'tag'};

if($page == 0){$page = 1}

$line_end = $page * 20;
$line_start = $line_end - 20;
$page_next = $page + 1;
$page_prev = $page - 1;

$line_cnt = 1;
$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
my @tags = split(/,/, $tags);
push(@tag_list, @tags);

if($admit == 1){
if($tag ne ""){
foreach $tags (@tags){
if($tags eq $tag){push(@article_adj, $_)}
}
}
else{push(@article_adj, $_)}
}

}
close(DAT);

foreach(@article_adj){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);

if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;

if($line_cnt > $line_end){$next_page = 1; last}
}



if($next_page == 1){$pager_next = qq|<a href="os.cgi?order=article&page=$page_next">next >></a>|}
else{$pager_next = '<span style="color:#000">next >></span>'}
if($page > 1){$pager_prev = qq|<a href="os.cgi?order=article&page=$page_prev"><< prev</a>|}
else{$pager_prev = '<span style="color:#000"><< prev</span>'}



foreach(@article_line){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;

if($pic ne ""){$pic_url = qq|<IMG class="list" SRC="./img/$pic">|}
else{$pic_url = "";}

if($body ne ""){$detail_link = qq|./index.cgi?order=focus&tar=$id|;}
elsif($pic ne ""){$detail_link = qq|./img/$pic|;}
else{$detail_link = "";}


$twitter_pr=qq|<a href="https://twitter.com/share" class="twitter-share-button" data-url="$site_url\index.cgi?order=focus&tar=$id" data-text="$title" data-count="none">Tweet</a><script>!function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src="//platform.twitter.com/widgets.js";fjs.parentNode.insertBefore(js,fjs);}}(document,"script","twitter-wjs");</script>|;
$facebook_pr=qq|<div class="fb-like" data-href="$site_url\index%2ecgi%3forder%3dfocus%26tar%3d$id" data-send="false" data-layout="button_count" data-width="100" data-show-faces="true"></div>|;
$googlepo_pr=qq|<g:plusone size="medium" href="$site_url\index.cgi?order=focus&tar=$id"></g:plusone>|;
$sns_buttons = "$twitter_pr $facebook_pr $googlepo_pr";

$twlauncher5::fds_pic = $pic_url;
$twlauncher5::fds_title = $title;
$twlauncher5::fds_intro = $intro;
$twlauncher5::fds_sns = $sns_buttons;
$twlauncher5::fds_col = "content";
$twlauncher5::fds_link = $detail_link;
$twlauncher5::fds_mode = "list";
twlauncher5::push_window();
}



if(@article_line == 0){
$twlauncher5::fds_title = $tag;
$twlauncher5::fds_body = $word{article0};
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}


$form_body = <<END;
<div class="pager"><pre>$pager_prev          $pager_next</pre></div>
END
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_na();



$location = $word{menu_article};
}



sub form_focus{

$tar = $in{'tar'};

$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
if($tar == $id){
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;
$intro =~ s/<br>/\n/g;
$body =~ s/<br>/\n/g;

if($pic ne ""){$pic_url =  qq|<a href="./img/$pic"><IMG class="article" SRC="./img/$pic"></a>|}
if($admit == 0){&form_index}
last;

}
}
close(DAT);

$twitter_pr=qq|<a href="https://twitter.com/share" class="twitter-share-button" data-url="$site_url\index.cgi?order=focus&tar=$id" data-text="$title" data-count="none">Tweet</a><script>!function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src="//platform.twitter.com/widgets.js";fjs.parentNode.insertBefore(js,fjs);}}(document,"script","twitter-wjs");</script>|;
$facebook_pr=qq|<div class="fb-like" data-href="$site_url\index%2ecgi%3forder%3dfocus%26tar%3d$id" data-send="false" data-layout="button_count" data-width="100" data-show-faces="true"></div>|;
$googlepo_pr=qq|<g:plusone size="medium" href="$site_url\index.cgi?order=focus&tar=$id"></g:plusone>|;
$sns_buttons = "$twitter_pr $facebook_pr $googlepo_pr";


$twlauncher5::fds_pic = $pic_url;
$twlauncher5::fds_title = $title;
$twlauncher5::fds_intro = $intro;
$twlauncher5::fds_body = $body;
$twlauncher5::fds_sns = $sns_buttons;
$twlauncher5::fds_col = "content";
twlauncher5::push_window();

$found = 0;
open(DAT, $article_log_location);
while(<DAT>){
chomp;
($log_id,$log_cnt) = split(/==/, $_);
if($log_id == $tar){$log_cnt++; $found = 1;}
$cnt_line = "$log_id==$log_cnt\n";
push(@new_log, $cnt_line);
}
if($found == 0){
$cnt_line = "$tar==1\n";
push(@new_log, $cnt_line);
}

open(DAT, ">$article_log_location");
print  DAT @new_log;
close (DAT);



$location = "$cat_titles{$cat_id} : $title";
}



sub form_shop{

$page = $in{'page'};
$tag = $in{'tag'};

if($page == 0){$page = 1}

$line_end = $page * 20;
$line_start = $line_end - 20;
$page_next = $page + 1;
$page_prev = $page - 1;

$line_cnt = 1;
$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
my @tags = split(/,/, $tags);
push(@tag_list, @tags);

if($admit == 1){
if($tag ne ""){
foreach $tags (@tags){
if($tags eq $tag){push(@article_adj, $_)}
}
}
else{push(@article_adj, $_)}
}

}
close(DAT);

foreach(@article_adj){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);

if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;

if($line_cnt > $line_end){$next_page = 1; last}
}



if($next_page == 1){$pager_next = qq|<a href="os.cgi?order=shop&page=$page_next">next >></a>|}
else{$pager_next = '<span style="color:#000">next >></span>'}
if($page > 1){$pager_prev = qq|<a href="os.cgi?order=shop&page=$page_prev"><< prev</a>|}
else{$pager_prev = '<span style="color:#000"><< prev</span>'}



foreach(@article_line){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$price =~ s/<equal>/=/g;
if($word{money_country} eq "USD"){$price=sprintf("%5.2f",$price);}
while($price =~ s/(.*\d)(\d\d\d)/$1,$2/){};
if($price ne ""){$price = "price : $word{money}$price";}

$order_bt_sc = <<END;
<form action="./index.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input type="hidden" name="order" id="order" value="cart" />
<input type="hidden" name="command" id="command" value="add" />
<input type="hidden" name="uid" id="uid" value="$uid" />
<input type="hidden" name="tar_id" id="tar_id" value="$id" />
<input type="hidden" name="pr_mode" id="pr_mode" value="$print_mode" />
$word{quantity} : <input name="tar_num" id="tar_num" type="text" value="1" style="width:25px" />
<input type="submit" name="button" id="button" value="$word{cart_add}" />
</form>
END

if($stock == 0){$stock_pr = 'In Stock'; $order_bt = $order_bt_sc;}
elsif($stock == 1){$stock_pr = 'Limited'; $order_bt = $order_bt_sc;}
elsif($stock == 2){$stock_pr = 'Out Of Stock'; $order_bt = '<br>';}

if($pic ne ""){$pic_url = qq|<IMG class="list" SRC="./img/$pic">|}
else{$pic_url = "";}

$detail_link = qq|./index.cgi?order=shop_focus&tar=$id|;

$twitter_pr=qq|<a href="https://twitter.com/share" class="twitter-share-button" data-url="$site_url\index.cgi?order=shop_focus&tar=$id" data-text="$title" data-count="none">Tweet</a><script>!function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src="//platform.twitter.com/widgets.js";fjs.parentNode.insertBefore(js,fjs);}}(document,"script","twitter-wjs");</script>|;
$facebook_pr=qq|<div class="fb-like" data-href="$site_url\index%2ecgi%3forder%3dfocus%26tar%3d$id" data-send="false" data-layout="button_count" data-width="100" data-show-faces="true"></div>|;
$googlepo_pr=qq|<g:plusone size="medium" href="$site_url\index.cgi?order=shop_focus&tar=$id"></g:plusone>|;
$sns_buttons = "$twitter_pr $facebook_pr $googlepo_pr";


$body = <<END;
$intro
<div align="center">
$price<br>
$stock_pr
$order_bt
</div>
END


$twlauncher5::fds_pic = $pic_url;
$twlauncher5::fds_title = $title;
$twlauncher5::fds_intro = $body;
$twlauncher5::fds_sns = $sns_buttons;
$twlauncher5::fds_col = "content";
$twlauncher5::fds_link = $detail_link;
$twlauncher5::fds_mode = "list";
twlauncher5::push_window();
}



if(@article_line == 0){
$twlauncher5::fds_title = $tag;
$twlauncher5::fds_body = $word{article0};
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}


$form_body = <<END;
<div style="text-align: center; clear: both"><pre>$pager_prev          $pager_next</pre></div>
END
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_na();



$location = "$shop_cat_titles{$cat}";
}


sub form_shop_focus{

$tar = $in{'tar'};

$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
if($tar == $id){
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$intro =~ s/<br>/\n/g;
$body =~ s/<br>/\n/g;
$price =~ s/<equal>/=/g;
if($word{money_country} eq "USD"){$price=sprintf("%5.2f",$price);}
while($price =~ s/(.*\d)(\d\d\d)/$1,$2/){};
if($price ne ""){$price = "price : $word{money}$price";}

$order_bt_sc = <<END;
<form action="./index.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input type="hidden" name="order" id="order" value="cart" />
<input type="hidden" name="command" id="command" value="add" />
<input type="hidden" name="uid" id="uid" value="$uid" />
<input type="hidden" name="tar_id" id="tar_id" value="$id" />
<input type="hidden" name="pr_mode" id="pr_mode" value="$print_mode" />
$word{quantity} : <input name="tar_num" id="tar_num" type="text" value="1" style="width:25px" />
<input type="submit" name="button" id="button" value="$word{cart_add}" />
</form>
END

if($stock == 0){$stock_pr = 'In Stock'; $order_bt = $order_bt_sc;}
elsif($stock == 1){$stock_pr = 'Limited'; $order_bt = $order_bt_sc;}
elsif($stock == 2){$stock_pr = 'Out Of Stock'; $order_bt = '<br>';}

if($pic ne ""){$pic_url =  qq|<a href="./img/$pic"><IMG class="article" SRC="./img/$pic"></a>|}
if($admit == 0){&form_index}
last;


}
}
close(DAT);

$body = <<END;
$body
<div align="center">
$price<br>
$stock_pr
$order_bt
</div>
END

$twitter_pr=qq|<a href="https://twitter.com/share" class="twitter-share-button" data-url="$site_url\index.cgi?order=focus&tar=$id" data-text="$title" data-count="none">Tweet</a><script>!function(d,s,id){var js,fjs=d.getElementsByTagName(s)[0];if(!d.getElementById(id)){js=d.createElement(s);js.id=id;js.src="//platform.twitter.com/widgets.js";fjs.parentNode.insertBefore(js,fjs);}}(document,"script","twitter-wjs");</script>|;
$facebook_pr=qq|<div class="fb-like" data-href="$site_url\index%2ecgi%3forder%3dfocus%26tar%3d$id" data-send="false" data-layout="button_count" data-width="100" data-show-faces="true"></div>|;
$googlepo_pr=qq|<g:plusone size="medium" href="$site_url\index.cgi?order=focus&tar=$id"></g:plusone>|;
$sns_buttons = "$twitter_pr $facebook_pr $googlepo_pr";


$twlauncher5::fds_pic = $pic_url;
$twlauncher5::fds_title = $title;
$twlauncher5::fds_intro = $intro;
$twlauncher5::fds_body = $body;
$twlauncher5::fds_sns = $sns_buttons;
$twlauncher5::fds_col = "content";
twlauncher5::push_window();



$location = "$shop_cat_titles{$cat_id} : $title";
}



sub form_cart{

### terminate section ###
$t_now = time;
$t_limit = $t_now - 86400;

$cart_locate = './cart';
opendir(DIR, $cart_locate);
@cart_list = readdir(DIR);
close(DIR);
foreach(@cart_list){
($cr_nam,$dtf)  = split(/\./, $_);
if($cr_nam < $t_limit){
unlink("$cart_locate\/$_");
}
}
### terminate section ###



$command = $in{'command'};
$tar_id = $in{'tar_id'};
$tar_num = $in{'tar_num'};



$cart_data = "./cart/$uid.cgi";

if($command eq "add"){

open(DATA, $cart_data);
while(<DATA>){
chomp;
($g_id,$g_num) = split(/,/, $_);
if($g_id == $tar_id){
$tar_num = $tar_num + $g_num;
$mes = $word{qantitiy_changed};
}
else{
$leave_line = "$g_id,$g_num\n";
push(@new_line, $leave_line);
}
}
$new_line = "$tar_id,$tar_num\n";
push(@new_line, $new_line);

close(DATA);
open (OUTF, ">$cart_data");
print  OUTF @new_line;
close (OUTF);

}

elsif($command eq "remove"){
open(DATA, $cart_data);
while(<DATA>){
($g_id,$g_num) = split(/,/, $_);
if($g_id ne $tar_id){push(@new_line, $_);}
}
$mes = $word{products_removed};
close(DATA);
open (OUTF, ">$cart_data");
print  OUTF @new_line;
close (OUTF);
}



%g_cat_id;
%g_title;
%g_price;

$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);

if($admit ne 0){

$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$price =~ s/<equal>/=/g;

$g_cat_id{$id} = $cat_id;
$g_title{$id} = $title;
$g_price{$id} = $price;

}

}
close(DAT);


$item_num = 1;

open(DAT, $cart_data);
while(<DAT>){
chomp;
($g_id,$g_num) = split(/,/, $_);

$s_sum = $g_price{$g_id} * $g_num;
$p_sum = $p_sum + $s_sum;

if($paypal_id ne ""){
$item = <<END;
<input type="hidden" name="item_name_$item_num" value="$g_title{$g_id}">
<input type="hidden" name="amount_$item_num" value="$g_price{$g_id}">
<input type="hidden" name="quantity_$item_num" value="$g_num">
END
push(@items, $item);
$item_num++;
}

if($word{money_country} eq "USD"){
$g_price{$g_id}=sprintf("%5.2f",$g_price{$g_id});
$s_sum=sprintf("%5.2f",$s_sum);
}
while($$g_price{$g_id} =~ s/(.*\d)(\d\d\d)/$1,$2/){};
while($s_sum =~ s/(.*\d)(\d\d\d)/$1,$2/){};



$g_line = <<END;
$word{product_name} : $g_title{$g_id}<br>
<br>
$word{price} : $word{money}$g_price{$g_id}<br>
$word{quantity} : $g_num<br>
$word{subtotal} : $word{money}$s_sum<br>
<div align="center" class="link"><input type="button" onClick="location.href='./index.cgi?order=cart&command=remove&tar_id=$g_id'"value="Delete"></div>
<hr>
<br>
END
push(@g_lines, $g_line);
}


if(@g_lines == 0){
$mes = qq|$mes $word{cart_empty}|;
}
else{
if($word{money_country} eq "USD"){$pr_p_sum=sprintf("%5.2f",$p_sum);}
else{$pr_p_sum=$p_sum}
while($pr_p_sum =~ s/(.*\d)(\d\d\d)/$1,$2/){};

$g_line = <<END;
<u><b>$word{total_price} : </b></u>
$word{money}$pr_p_sum
<br>
END
push(@g_lines, $g_line);


$g_line = <<END;
<div align="center">
<form action="https://www.paypal.com/cgi-bin/webscr" method="post">
<input type="hidden" name="cmd" value="_cart">
<input type="hidden" name="upload" value="1">
<input type="hidden" name="business" value="$paypal_id">
<input type="hidden" name="currency_code" value="$word{money_country}">
@items
<input type="submit" value="$word{checkout_button}">
</form>
</div>
END
push(@g_lines, $g_line);

}


if($mes ne ""){
$body = <<END;
$mes
END
$twlauncher5::fds_title = $word{message};
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}

if(@g_lines != 0){
$body = <<END;
@g_lines
END
$twlauncher5::fds_title = $word{cart_name};
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}


$location = $word{cart_name};
}



sub operation{

$body =<<END;
<div style=" width:100%; height:100%; background-color:#000; font-size:24px; color:#FFF; padding:5px;">
<span style="color=#00FFFF; font-size=16px">Welcome to MARK 5</span><br>
<br>
<span style="color=#00BBBB; font-size=16px">Starting Operations...</span><br>
<br>
</div>
END

print "Set-Cookie: user=$user; path=/;\n";
print "Set-Cookie: pwd=$pwd; path=/;\n";

$location = "Login";

$meta_lines = <<END;
<meta http-equiv="Refresh" content="3;URL=./operation.cgi">
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Cache-Control" content="no-cache">
<meta http-equiv="Expires" content="Thu, 01 Dec 1994 16:00:00 GMT">
END

$twlauncher5::site_title = "$site_title";
$twlauncher5::location = " : $location";
$twlauncher5::meta = "$meta_lines";

twlauncher5::head_launch();

print $body;

twlauncher5::foot_launch();
}



sub img_resize{

$resized_img = qq|<div align="center"><a href="$tar_img"><IMG SRC="$tar_img" width="100%" border="0"></a></div>|;
$resized_img_ph = qq|<a href="$tar_img"><IMG SRC="$tar_img" width="$ph_width" border="0"></a>|;
$resized_img_nl = qq|<div align="center"><IMG SRC="$tar_img" width="100%" border="0"></div>|;
$resized_img_article = qq|<div align="center"><a href="./index.cgi?order=focus&tar=$id"><IMG SRC="$tar_img" width="100%" border="0"></a></div>|;
$resized_img_article_ph = qq|<a href="./index.cgi?order=focus&tar=$id"><IMG SRC="$tar_img" width="$ph_width" border="0"></a>|;
$resized_img_shop = qq|<div align="center">a href="./index.cgi?order=shop_focus&tar=$id"><IMG SRC="$tar_img" width="100%" border="0"></a></div>|;

}



sub output{

$twlauncher5::site_title = "$site_title";
$twlauncher5::location = " : $location";
$twlauncher5::layout_order = "layout.css";


twlauncher5::head_launch();
twlauncher5::output();
twlauncher5::foot_launch();

}


__END__
