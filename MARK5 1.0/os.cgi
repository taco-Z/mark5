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
if($sum eq "user"){$ip_user = $prm}
if($sum eq "pwd"){$ip_pwd = $prm}
if($sum eq "pr_mode"){$pr_mode = $prm}
}

&ReadParse;
$order = $in{'order'};
$command = $in{'command'};
$ch_mode = $in{'pr_mode'};

&read_data;
&agent_check;
&user_check;
&form_menu;

if($order eq "" or $order eq "index"){&index}
elsif($order eq "edit_index"){&edit_index}
elsif($order eq "edit_article"){&edit_article}
elsif($order eq "edit_shop_article" and $shop_sw == 1){&edit_shop_article}
elsif($order eq "edit_handf"){&edit_handf}
elsif($order eq "edit_extra"){&edit_extra}
elsif($order eq "edit_css"){&edit_css}
elsif($order eq "edit_layout"){&edit_layout}
elsif($order eq "edit_user"){&edit_user}
elsif($order eq "edit_meta"){&edit_meta}
elsif($order eq "edit_ini"){&edit_ini}
elsif($order eq "access_log"){&access_log}
elsif($order eq "login_log"){&login_log}
else{&index}

&output;



sub read_data{

$lockdir = './lockdir';

 $time = time;
if(-e $lockdir){
if((stat($lockdir))[9] < $time-30){
rmdir($lockdir);
}
}


%word;

if(-e "./dat/lang_set.cgi"){$dat_location = "./dat/lang_set.cgi"; $lang_mode="";}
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


open(DAT, $dat_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

$word{$sub} = $prm;
}



if($order eq "edit_ini" and $command eq "new_save"){
$site_title = $in{'site_title'};
$number_miniart = $in{'number_miniart'};
$tag_sw = $in{'tag_sw'};
$tag_title = $in{'tag_title'};
$shop_sw = $in{'shop_sw'};
$shop_title = $in{'shop_title'};
$paypal_id = $in{'paypal_id'};
$news_sw = $in{'news_sw'};
$rank_sw = $in{'rank_sw'};
}
else{
$ini_location = "./dat/ini.cgi";
open(DAT, $ini_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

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
}



$jquery_line = <<END;
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
<script src="http://www.google.com/jsapi"></script>
<script>google.load("jquery", "1");</script>
<script type="text/javascript" src="./lib/modcoder_excolor/jquery.modcoder.excolor.js"></script>
<script type="text/javascript" src="./lib/tab.js"></script>
<script type="text/javascript" src="./lib/footerFixed.js"></script>
<script src="//tinymce.cachefly.net/4.0/tinymce.min.js"></script>
<script type="text/javascript">
tinymce.init({
    selector: "textarea.editme",
    height : "300",
    plugins: [
        "link",
        "image",
        "code"
    ],
    toolbar: "insertfile undo redo | styleselect | bold italic | alignleft aligncenter alignright alignjustify | bullist numlist outdent indent | link image | code"
});
</script>
END

$twlauncher5::meta = "$jquery_line";

%ar_titles;
%ar_admit;

$article_location = "./dat/article.cgi";
open(DAT, $article_location);
@article_data = <DAT>; 
foreach(@article_data){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$ar_titles{"$id"} = $title;
$ar_admit{"$id"} = $admit;
}
close(DAT);



@article_data = reverse sort { (split(/==/,$a))[0] <=> (split(/==/,$b))[0] } @article_data;

$cnt = 0;
foreach(@article_data){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);

($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($id);
$year = $year - 100;
$mon= ('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec') [$mon];

if($admit == 1){
$ar_new = qq|<a href="./index.cgi?order=focus&tar=$id"><div style="float:left">$title</div><div style="text-align: right"><span style="font-size:12px; color:#999">$mon $mday, $year</span></div></a>|;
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
chomp;
($log_id,$log_cnt) = split(/==/, $_);
if($ar_titles{"$log_id"} ne "" and $ar_admit{"$log_id"} == 1){
$chart_line = qq|<a href="./index.cgi?order=focus&tar=$log_id"><div style="float:left">$ar_titles{"$log_id"}</div><div style="text-align: right"><span style="font-size:12px; color:#999">${log_cnt}view</span></div></a>|;
push(@article_chart, $chart_line);
$cnt++;
}
if($cnt >= 10){last;}
}

}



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



sub user_check{

%user_name;

$user_found = 0;
$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
chomp;
($user_id,$rank,$user,$pwd) = split(/==/, $_);
$user =~ s/<equal>/=/g;
$pwd =~ s/<equal>/=/g;

$ip_pwd_cd = crypt($ip_pwd, substr($pwd, 0, 2));

$user_name{$user_id} = $user;

if($user eq $ip_user and $pwd eq $ip_pwd_cd){
$user_found = 1;
$ip_user_id = $user_id;
$ip_rank = $rank;
}

}

if($user_found == 0){&user_error; exit;}

}



sub form_menu{

if($ip_rank eq "master"){$rank_p = "Master"}
elsif($ip_rank eq "staff"){$rank_p = "Staff"}
elsif($ip_rank eq "writer"){$rank_p = "Writer"}
else{$rank_p = "Unknown"}



$form_body = <<END;
<div style="float:left">User ID</div>
<div style="text-align:right; color:#FF0066;">$ip_user</div>
<div style="float:left">User Level</div>
<div style="text-align:right; color:#FF0066;">$rank_p</div>
<br>
<div style="float:left"><Input type="button" value="$word{menu_user_setting}" onClick="location.href='./os.cgi?order=edit_user'"></div>
<div style="text-align:right"><Input type="button" value="$word{menu_logout}" onClick="location.href='./operation.cgi?command=logout'"></div>
END
$twlauncher5::fds_title = $word{menu_user_info};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();



if($ip_rank eq "master" or $ip_rank eq "staff"){
$form_body = <<END;
<div align="center"><Input type="button" value="$word{menu_boot_uploader}" onClick="window.open('./uploader.cgi', '', 'width=580,height=720,menubar=no,toolbar=no,location=no,status=no,scrollbars=yes')"></div>
END
$twlauncher5::fds_title = $word{menu_uploader};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'extra';
twlauncher5::push_window();
}



$form_body = <<END;
<div align="center"><Input type="button" value="$word{menu_view_home}" onClick="window.open('./index.cgi')"></div>
END
$twlauncher5::fds_title = $word{menu_view_site};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'extra';
twlauncher5::push_window();



if($ip_rank eq "master" or $ip_rank eq "staff"){
$form_body = <<END;
<ul>
<li><a href="./os.cgi?order=edit_index">$word{menu_edit_homepage}</a></li>
<li><a href="./os.cgi?order=edit_extra">$word{menu_extra}</a></li>
<li><a href="./os.cgi?order=edit_handf">$word{menu_handf}</a></li>
</ul>
END
$twlauncher5::fds_title = $word{menu_edit};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}



$form_body = <<END;
<ul>
<li><a href="./os.cgi?order=edit_article&command=new">$word{menu_article_new}</a></li>
<li><a href="./os.cgi?order=edit_article&command=edit">$word{menu_article_edit}</a></li>
</ul>
END
$twlauncher5::fds_title = $word{menu_article_title};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();


if($ip_rank eq "master" or $ip_rank eq "staff"){
if($shop_sw == 1){
$form_body = <<END;
<ul>
<li><a href="./os.cgi?order=edit_shop_article&command=new">$word{menu_new_product}</a></li>
<li><a href="./os.cgi?order=edit_shop_article&command=edit">$word{menu_edit_product}</a></li>
</ul>
END
$twlauncher5::fds_title = $word{menu_shop_title};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}
}



if($ip_rank eq "master"){
$form_body = <<END;
<ul>
<li><a href="./os.cgi?order=edit_css">$word{menu_css}</a></li>
<li><a href="./os.cgi?order=edit_layout">$word{menu_layout}</a></li>
<li><a href="./os.cgi?order=edit_meta">$word{menu_header}</a></li>
<li><a href="./os.cgi?order=edit_ini">$word{menu_general}</a></li>
</ul>
END
$twlauncher5::fds_title = $word{menu_setting_title};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}


if($ip_rank eq "master"){
$form_body = <<END;
<ul>
<li><a href="./os.cgi?order=access_log">$word{menu_access_log}</a></li>
<li><a href="./os.cgi?order=login_log">$word{menu_os_log}</a></li>
</ul>
END
$twlauncher5::fds_title = $word{menu_log_title};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'navi';
twlauncher5::push_window();
}


$form_body = <<END;
@ar_news
END
$twlauncher5::fds_title = $word{menu_newest};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'extra';
twlauncher5::push_window();


$form_body = <<END;
@article_chart
END
$twlauncher5::fds_title = $word{menu_popular};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'extra';
twlauncher5::push_window();

}



sub index{

if($ip_rank eq "master"){
if($site_title eq ""){push(@index_mes, qq|<br><br><a href="./os.cgi?order=edit_ini"><span style="color:#FF0066">$word{edit_index_error_title}</span></a>|)}
}


$form_body = <<END;
$word{welcome_message}
END
$twlauncher5::fds_title = $word{welcome};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$form_body = <<END;
Turbo-Works Content Management System MARK 5<br>
System Ver. : $ver<br>
Language Set : $word{lang}<br>
Language Set Ver. : $word{ver}<br>
END
$twlauncher5::fds_title = $word{system_info};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


if(@index_mes != ""){
$form_body = <<END;
<span style="color:#FF0066">$word{edit_index_error_message}</span>
@index_mes
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}



$today = time;
$yesterday = $today - 86400;
($t_sec, $t_min, $t_hour, $t_mday, $t_mon, $t_year, $t_wday, $t_yday, $t_isdst) = localtime($today);
$t_year = $t_year + 1900;
$t_mon = $t_mon + 1;

($y_sec, $y_min, $y_hour, $y_mday, $y_mon, $y_year, $y_wday, $y_yday, $y_isdst) = localtime($yesterday);
$y_year = $y_year + 1900;
$y_mon = $y_mon + 1;

$l_year = $t_year;
$l_mon = $t_mon - 1;
if($l_mon == 0){
$l_year = $t_year -1;
$l_mon = 12;
}


$access_today = 0;
$access_yesterday = 0;
$access_month = 0;
$access_year = 0;
$access_lastmonth = 0;
$access_lastyear = 0;

$log_data = "./dat/access_log.cgi";
open(DAT, $log_data);
while(<DAT>){
chomp;
($log_time,$log_agent,$log_ip,$log_host,$log_langage) = split(/==/, $_);
($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($log_time);
$year = $year + 1900;
$mon = $mon + 1;
if($t_year == $year and $t_mon == $mon and $t_mday == $mday){
$access_today++;
}
if($y_year == $year and $y_mon == $mon and $y_mday == $mday){
$access_yesterday++;
}
if($t_year == $year and $t_mon == $mon){
$access_month++;
}
if($t_year == $year){
$access_year++;
}
if($l_year == $year and $l_mon == $mon){
$access_lastmonth++;
}
if(($l_year - 1) == $year){
$access_lastyear++;
}
}


$bar_today = 0;
$bar_yesterday = 0;
$bar_month = 0;
$bar_lastmonth = 0;
$bar_year = 0;
$bar_lastyear = 0;


if($access_today > $access_yesterday){
$bar_today = "200";
$bar_yesterday = int($access_yesterday / $access_today * 200);
}
elsif($access_today < $access_yesterday){
$bar_yesterday = "200";
$bar_today = int($access_today / $access_yesterday * 200);
}
else{
$bar_today = "200";
$bar_yesterday = "200";
}

if($access_month > $access_lastmonth){
$bar_month = "200";
$bar_lastmonth = int($access_lastmonth / $access_month * 200);
}
elsif($access_month < $access_lastmonth){
$bar_lastmonth = "200";
$bar_month = int($access_month / $access_lastmonth * 200);
}
else{
$bar_month = "200";
$bar_lastmonth = "200";
}

if($access_year > $access_lastyear){
$bar_year = "200";
$bar_lastyear = int($access_lastyear / $access_year * 200);
}
elsif($access_year < $access_lastyear){
$bar_lastyear = "200";
$bar_year = int($access_year / $access_lastyear * 200);
}
else{
$bar_year = "200";
$bar_lastyear = "200";
}


$form_body = <<END;
<table>
<tr>
<td align="right">$word{today}</td><td align="left"><div style="background: #0066ff; border: none; width: $bar_today\px">&nbsp;$access_today</div></td>
</tr>
<tr>
<td align="right">$word{yesterday}</td><td align="left"><div style="background: #0066ff; border: none; width: $bar_yesterday\px">&nbsp;$access_yesterday</div></td>
</tr>
<tr>
<td align="right">$word{this_month}</td><td align="left"><div style="background: #009966; border: none; width: $bar_month\px">&nbsp;$access_month</div></td>
</tr>
<tr>
<td align="right">$word{last_month}</td><td align="left"><div style="background: #009966; border: none; width: $bar_lastmonth\px">&nbsp;$access_lastmonth</div></td>
</tr>
<tr>
<td align="right">$word{this_year}</td><td align="left"><div style="background: #ff9900; border: none; width: $bar_year\px">&nbsp;$access_year</div></td>
</tr>
<tr>
<td align="right">$word{last_year}</td><td align="left"><div style="background: #ff9900; border: none; width: $bar_lastyear\px">&nbsp;$access_lastyear</div></td>
</tr>
</table>
END
$twlauncher5::fds_title = $word{site_access};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();



$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);

if($ip_rank eq "writer"){
if($admit == 0 and $ip_user_id == $writer){
unshift(@article_line,$_);
}
}

else{
if($admit == 0){
unshift(@article_line,$_);
}
}


}
close(DAT);


%article_view;
foreach(@article_log){
chomp;
($log_id,$log_cnt) = split(/==/, $_);
$article_view{$log_id} = $log_cnt;
}

foreach(@article_line){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;


($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($id);
$year = $year - 100;
$mon= ('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec') [$mon];


$article_line = <<END;
<tr>
<td>$title</td>
<td><span style="font-size=12px; color:#999">$mon $mday, $year</span></td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="edit_forcus" />
<input type="submit" name="button" id="button" value="$word{edit}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="delete" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
</tr>
END

push(@article_lines, $article_line);
}

unless(@article_lines == 0){
unshift(@article_lines, '<table>');
push(@article_lines, '</table>');
}
else{
push(@article_lines, 'No Articles Pending');
}

$form_body = <<END;
@article_lines
END
$twlauncher5::fds_title = $word{pa};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();



$location = $word{menu_main};

}



sub edit_index{

unless($ip_rank eq "master" or $ip_rank eq "staff"){&user_error;}


if($command eq "save"){

$title = $in{'title'};
$index_body = $in{'index_body'};
$index_sw = $in{'index_sw'};

$title =~ s/=/<equal>/g;
$index_body =~ s/=/<equal>/g;

$index_body =~ s/\r\n/<br>/g;
$index_body =~ s/\r/<br>/g;
$index_body =~ s/\n/<br>/g;


$new_index_dat = <<END;
title==$title
body==$index_body
index_sw==$index_sw
END


&lock;
if($save_error != 1){
$index_location = "./dat/index.cgi";
open(DAT, ">$index_location");
print  DAT $new_index_dat;
close (DAT);
&unlock;
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$index_location = "./dat/index.cgi";
open(DAT, $index_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

$prm =~ s/<br>/\n/g;

if($sub eq "title"){$title = $prm}
elsif($sub eq "body"){$index_body = $prm}
elsif($sub eq "index_sw"){$index_sw = $prm}
}
close(DAT);

if($index_sw == 1){$index_sw_ch = "checked"}

$form_body = <<END;
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{title}<br>
<input name="title" id="title" type="text" value="$title" />
<br>
<br>
$word{body}<br>
<textarea name="index_body" id="index_body"  class="editme">$index_body</textarea>
<br>
<br>
$word{edit_top_sw} : 
<input name="index_sw" type="checkbox" id="index_sw" value="1" $index_sw_ch>
<br>
<br>
<input type="hidden" name="order" id="order" value="edit_index" />
<input type="hidden" name="command" id="command" value="save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
END
$twlauncher5::fds_title = $word{menu_edit_homepage};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_edit_homepage};

}



sub edit_article{

if($command eq "up" or $command eq "down"){

$tar_id = $in{'tar_id'};
$tags = $in{'tags'};

$data_location = "./dat/article.cgi";
open(DAT, $data_location);
@data_line = <DAT>; 
if($command eq "down"){@data_line = reverse(@data_line)}

$line_cnt = 0;
$line_ch = 0;
foreach(@data_line){
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;

if($id == $tar_id){
$movein_cnt = $line_cnt + 1;
$new_dat_line[$movein_cnt] = $_;
$line_ch = 1;
$move_name = $title;
}
else{
$new_dat_line[$line_cnt] = $_;
$line_cnt++;
if($line_ch == 1){
$line_cnt++;
$line_ch = 0;
}
}

}

if($command eq "down"){@new_dat_line = reverse(@new_dat_line)}
if($command eq "down"){@else_dat_line = reverse(@else_dat_line)}
push(@new_dat_line, @else_dat_line);

&lock;
if($save_error != 1){
open(DAT, ">$data_location");
print  DAT @new_dat_line;
close (DAT);
&unlock;
}


if($save_error != 1){
if($command eq "up"){$mes = "$mes<br>$move_name $word{moved_up}"}
elsif($command eq "down"){$mes = "$mes<br>$move_name $word{moved_down}"}
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

$command = "edit";
}



if($command eq "delete"){

$tar_id = $in{'tar_id'};

$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
if($tar_id == $id){
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;
last;
}
}

$form_body = <<END;
$word{delete_ask}<br>
$word{deleting_item} : $title
<br>
<br>
<table border="0" cellpadding="0" cellspacing="10"><tr>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$tar_id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="deletion" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="order" type="hidden" id="order" value="edit_article" />
<input name="button" type="submit" id="button" value="$word{cancel}" />
</form>
</td>
</tr></table>
END
$twlauncher5::fds_title = $word{delete_item};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



if($command eq "deletion"){

$tar_id = $in{'tar_id'};

$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;

if($id == $tar_id){
$tar_name = $title;
unlink ("./img/$pic");
}
else{
push(@new_article_dat, $_);
}

}

&lock;
if($save_error != 1){
$article_location = "./dat/article.cgi";
open(DAT, ">$article_location");
print  DAT @new_article_dat;
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$tar_name $word{deleted}";
}
else{
$mes = qq|$mes<br><div align="center"><a href="javascript:history.back()">$word{back}</a></div>|;
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$command = "";

}



if($command eq "new_save" or $command eq "edit_save" ){

$ph_data = $in{'ph'};
$ph_name   = $incfn{"ph"};
$del_ph = $in{'del_ph'};
$pic = $in{'pic'};

$tags = $in{'tags'};;
$title = $in{'title'};
$intro = $in{'intro'};
$body = $in{'body'};

$writer = $in{'writer'};
$admit = $in{'admit'};

$intro =~ s/=/<equal>/g;
$title =~ s/=/<equal>/g;

$body =~ s/=/<equal>/g;
$writer =~ s/=/<equal>/g;

$intro =~ s/\r\n/<br>/g;
$intro =~ s/\r/<br>/g;
$intro =~ s/\n/<br>/g;
$body =~ s/\r\n/<br>/g;
$body =~ s/\r/<br>/g;
$body =~ s/\n/<br>/g;

$error_sw = 0;
if($title eq ""){push(@errors, qq|<span style="color:#FF0066">$word{edit_article_notitle}</span><br>|); $error_sw = 1;}


if($error_sw == 0){

if($command eq "edit_save"){
if($del_ph eq "del"){unlink ("./img/$pic"); $pic = "";}
if($ph_data ne ""){unlink ("./img/$pic")}
}

$ph_id = time;
if($ph_data ne ""){
if($ph_name =~ /(\.jpg|\.jpeg|\.jpe|\.jfif|\.jfi|\.jif)$/i){$ph_ex = ".jpg"; $ex_error = 0;}
elsif($ph_name =~ /\.gif$/i){$ph_ex = ".gif"; $ex_error = 0;}
elsif($ph_name =~ /\.png$/i){$ph_ex = ".png"; $ex_error = 0;}
elsif($ph_name =~ /\.bmp$/i){$ph_ex = ".bmp"; $ex_error = 0;}
else{$ex_error = 1;}

if($ex_error == 0){
$pic = "$ph_id$ph_ex";
open OUT,">./img/$pic";
binmode OUT;
print OUT $ph_data;
close OUT;
}
elsif($ex_error == 1){
$pic = "";
$pc_error = qq|<span style="color:#FF0066">$word{pic_type_error}</span>|;
}
}


if($command eq "new_save"){$article_id = time}
elsif($command eq "edit_save"){$article_id = $in{'tar_id'}}

$new_article_dat = "$article_id==$tags==$pic==$title==$intro==$body==$writer==$admit\n";

if($command eq "edit_save"){
$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
if($article_id == $id){push(@article_dat, $new_article_dat)}
else{push(@article_dat, "$_\n")}
}
}

&lock;
if($save_error != 1){
$article_location = "./dat/article.cgi";
if($command eq "new_save"){open(DAT, ">>$article_location"); print  DAT $new_article_dat;}
elsif($command eq "edit_save"){open(DAT, ">$article_location"); print  DAT @article_dat;}
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$pc_error ";
}
else{
$mes = qq|$mes<br><div align="center"><a href="javascript:history.back()">$word{back}</a></div>|;
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$command = "";

}
elsif($command eq "new_save" and $error_sw == 1){$command = "new"}
elsif($command eq "edit_save" and $error_sw == 1){$command = "edit_forcus"}

}



if($command eq "new"){

if($error_sw == 1){
$form_body = <<END;
@errors
<span style="color:#FF0066">$word{select_pic_again}</span>
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}



if($ip_rank eq "writer"){
$admit_form = qq|<input type="hidden" name="admit" id="admit" value="0" />|;
}
else{
$admit_form = <<END;
<input type="radio" name="admit" id="admit" value="1" checked>
$word{post}<br>
<input type="radio" name="admit" id="admit" value="0">
$word{pa}<br>
END
}

if($ip_rank eq "writer"){$writer = $ip_user_id}
else{$writer = ""}

$order = "edit_article";
$command = "new_save";
&article_form;

}



if($command eq "" or $command eq "edit"){

$page = $in{'page'};
$tar_tag = $in{'tar_tag'};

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

if($tar_tag ne ""){
foreach $tags (@tags){
if($tags eq $tar_tag){push(@article_adj, $_)}
}
}
else{push(@article_adj, $_)}
}
close(DAT);

foreach(@article_adj){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);

if($ip_rank eq "writer"){
if($ip_user_id == $writer){
if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;
}
}
else{
if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;
}

if($line_cnt > $line_end){$next_page = 1; last}
}

%tags = ();
foreach(@tag_list){
$tags{$_} = $_;
}
foreach(keys(%tags)){
if($_ eq $tar_tag){$select = 'selected'}
else{$select = ''}
$option_line = qq|<option value="$_" $select>$_</option>|;
push(@tag_select, $option_line);
}


if($next_page == 1){$pager_next = qq|<a href="os.cgi?order=edit_article&page=$page_next">Next >></a>|}
else{$pager_next = '<span style="color:#000">next >></span>'}
if($page > 1){$pager_prev = qq|<a href="os.cgi?order=edit_article&page=$page_prev"><< Prev</a>|}
else{$pager_prev = '<span style="color:#000"><< prev</span>'}

%article_view;
foreach(@article_log){
chomp;
($log_id,$log_cnt) = split(/==/, $_);
$article_view{$log_id} = $log_cnt;
}

foreach(@article_line){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;

if($admit == 1){$ad_p = ""}
if($admit == 0){$ad_p = qq|<span style="color:#FF0066">PA</span>|}

($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($id);
$year = $year - 100;
$mon= ('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec') [$mon];

$article_line = <<END;
<tr>
<td width="200">$title</td>
<td><span style="font-size:12px; color:#999">$mon $mday, $year</span></td>
<td><span style="font-size:12px; color:#999">$article_view{$id}view</span></td>
<td><span style="font-size:12px; color:#999">$ad_p</span></td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="edit_forcus" />
<input type="submit" name="button" id="button" value="$word{edit}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="up" />
<input type="hidden" name="page" id="page" value="$page" />
<input type="submit" name="button" id="button" value="$word{up}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="down" />
<input type="hidden" name="page" id="page" value="$page" />
<input type="submit" name="button" id="button" value="$word{down}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="hidden" name="command" id="command" value="delete" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
</tr>
END

push(@article_lines, $article_line);
}

unless(@article_lines == 0){
unshift(@article_lines, '<table width="98%" border="0" cellpadding="3" cellspacing="3">');
push(@article_lines, '</table>');
}
else{
push(@article_lines, $word{article0});
}


$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<div align="center">
$word{select_tags} : <select name="tar_tag">
<option value="" >- ALL -</option>
@tag_select
</select>
<input type="hidden" name="order" id="order" value="edit_article" />
<input type="submit" name="button" id="button" value="$word{select}" />
</div>
</form>
<br>
@article_lines
<br>
<div style="text-align: center"><pre>$pager_prev     Page : $page     $pager_next</pre></div>
END
$twlauncher5::fds_title = $word{menu_article_edit};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



if($command eq "edit_forcus"){

$tar_id = $in{'tar_id'};

if($error_sw == 1){
$form_body = <<END;
@errors
<span style="color:#FF0066">$word{select_pic_again}.</span>
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}


elsif($error_sw == 0){
$article_location = "./dat/article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
($id,$tags,$pic,$title,$intro,$body,$writer,$admit) = split(/==/, $_);
if($tar_id == $id){
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;
$intro =~ s/<br>/\n/g;
$body =~ s/<br>/\n/g;

if($pic ne ""){$ph_ex = 1}else{$ph_ex = 0}

last;

}
}
close(DAT);

}


if($pic ne ""){$pcheck0 = qq|<a href="./img/$pic" target="blank">[$word{see_pic}]</a><br><input type="checkbox" name="del_ph" value="del"> : $word{delete_pic}<br>|;}
else{$pcheck0 = "";}


if($ip_rank eq "writer"){
$admit_form = qq|<input type="hidden" name="admit" id="admit" value="$admit" />|;
}
else{
if($admit == 1){$admit_ch1 = "checked"}
if($admit == 0){$admit_ch0 = "checked"}
$admit_form = <<END;
<input type="radio" name="admit" id="admit" value="1" $admit_ch1>
$word{post}<br>
<input type="radio" name="admit" id="admit" value="0" $admit_ch0>
$word{pa}<br>
END
}

$order = "edit_article";
$command = "edit_save";
&article_form;

}


$location = $word{menu_article};

}



sub article_form{

$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{category}<br>
<input name="tags" id="tags" type="text" value="$tags" />
<br>
<br><br>
$word{title}<br>
<input name="title" id="title" type="text" value="$title" />
<br>
<br><br>
$word{main_pic}<br>
<input name="ph" id="ph" type="file" /><br>
$pcheck0<br>
<br><br>
$word{introduction}<br>
<textarea name="intro" id="intro" class="editme">$intro</textarea>
<br>
<br>
$word{body}<br>
<textarea name="body" id="body" class="editme">$body</textarea>
<br>
<br><br>
$admit_form
<input type="hidden" name="order" id="order" value="$order" />
<input type="hidden" name="command" id="command" value="$command" />
<input type="hidden" name="tar_id" id="tar_id" value="$tar_id" />
<input type="hidden" name="pic" id="pic" value="$pic" />
<input type="hidden" name="writer" id="writer" value="$writer" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{article};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



sub edit_shop_article{

if($command eq "up" or $command eq "down"){

$tar_id = $in{'tar_id'};
$tags = $in{'tags'};

$data_location = "./dat/shop_article.cgi";
open(DAT, $data_location);
@data_line = <DAT>; 
if($command eq "down"){@data_line = reverse(@data_line)}

$line_cnt = 0;
$line_ch = 0;
foreach(@data_line){
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;

if($id == $tar_id){
$movein_cnt = $line_cnt + 1;
$new_dat_line[$movein_cnt] = $_;
$line_ch = 1;
$move_name = $title;
}
else{
$new_dat_line[$line_cnt] = $_;
$line_cnt++;
if($line_ch == 1){
$line_cnt++;
$line_ch = 0;
}
}

}

if($command eq "down"){@new_dat_line = reverse(@new_dat_line)}
if($command eq "down"){@else_dat_line = reverse(@else_dat_line)}
push(@new_dat_line, @else_dat_line);

&lock;
if($save_error != 1){
open(DAT, ">$data_location");
print  DAT @new_dat_line;
close (DAT);
&unlock;
}


if($save_error != 1){
if($command eq "up"){$mes = "$mes<br>$move_name $word{moved_up}"}
elsif($command eq "down"){$mes = "$mes<br>$move_name $word{moved_down}"}
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

$command = "edit";
}



if($command eq "delete"){

$tar_id = $in{'tar_id'};

$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my ($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
if($tar_id == $id){
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;
last;
}
}

$form_body = <<END;
$word{delete_ask}<br>
$word{deleting_item} : $title
<br>
<br>
<table border="0" cellpadding="0" cellspacing="10"><tr>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$tar_id" />
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="hidden" name="command" id="command" value="deletion" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="order" type="hidden" id="order" value="edit_shop_article" />
<input name="button" type="submit" id="button" value="$word{cancel}" />
</form>
</td>
</tr></table>
END
$twlauncher5::fds_title = $word{delete_item};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



if($command eq "deletion"){

$tar_id = $in{'tar_id'};

$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$title =~ s/\"/&quot;/g;
$tags =~ s/<equal>/=/g;
$tags =~ s/\"/&quot;/g;
$body =~ s/<equal>/=/g;
$body =~ s/\"/&quot;/g;

if($id == $tar_id){
$tar_name = $title;
unlink ("./img/$pic");
}
else{
push(@new_article_dat, $_);
}

}

&lock;
if($save_error != 1){
$article_location = "./dat/shop_article.cgi";
open(DAT, ">$article_location");
print  DAT @new_article_dat;
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$tar_name $word{deleted}";
}
else{
$mes = qq|$mes<br><div align="center"><a href="javascript:history.back()">$word{back}</a></div>|;
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$command = "";

}



if($command eq "new_save" or $command eq "edit_save" ){

$ph_data = $in{'ph'};
$ph_name   = $incfn{"ph"};
$del_ph = $in{'del_ph'};
$pic = $in{'pic'};

$tags = $in{'tags'};;
$title = $in{'title'};
$intro = $in{'intro'};
$body = $in{'body'};

$price = $in{'price'};
$stock = $in{'stock'};

$admit = $in{'admit'};

$intro =~ s/=/<equal>/g;
$title =~ s/=/<equal>/g;

$body =~ s/=/<equal>/g;
$writer =~ s/=/<equal>/g;

$intro =~ s/\r\n/<br>/g;
$intro =~ s/\r/<br>/g;
$intro =~ s/\n/<br>/g;
$body =~ s/\r\n/<br>/g;
$body =~ s/\r/<br>/g;
$body =~ s/\n/<br>/g;

$error_sw = 0;
if($title eq ""){push(@errors, qq|<span style="color:#FF0066">$word{product_name_error}</span><br>|); $error_sw = 1;}


if($error_sw == 0){

if($command eq "edit_save"){
if($del_ph eq "del"){unlink ("./img/$pic"); $pic = "";}
if($ph_data ne ""){unlink ("./img/$pic")}
}

$ph_id = time;
if($ph_data ne ""){
if($ph_name =~ /(\.jpg|\.jpeg|\.jpe|\.jfif|\.jfi|\.jif)$/i){$ph_ex = ".jpg"; $ex_error = 0;}
elsif($ph_name =~ /\.gif$/i){$ph_ex = ".gif"; $ex_error = 0;}
elsif($ph_name =~ /\.png$/i){$ph_ex = ".png"; $ex_error = 0;}
elsif($ph_name =~ /\.bmp$/i){$ph_ex = ".bmp"; $ex_error = 0;}
else{$ex_error = 1;}

if($ex_error == 0){
$pic = "$ph_id$ph_ex";
open OUT,">./img/$pic";
binmode OUT;
print OUT $ph_data;
close OUT;
}
elsif($ex_error == 1){
$pic = "";
$pc_error = qq|<span style="color:#FF0066">$word{pic_type_error}</span>|;
}
}


if($command eq "new_save"){$article_id = time}
elsif($command eq "edit_save"){$article_id = $in{'tar_id'}}

$new_article_dat = "$article_id==$tags==$pic==$title==$intro==$body==$price==$stock==$admit\n";

if($command eq "edit_save"){
$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
if($article_id == $id){push(@article_dat, $new_article_dat)}
else{push(@article_dat, "$_\n")}
}
}

&lock;
if($save_error != 1){
$article_location = "./dat/shop_article.cgi";
if($command eq "new_save"){open(DAT, ">>$article_location"); print  DAT $new_article_dat;}
elsif($command eq "edit_save"){open(DAT, ">$article_location"); print  DAT @article_dat;}
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$pc_error ";
}
else{
$mes = qq|$mes<br><div align="center"><a href="javascript:history.back()">$word{back}</a></div>|;
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$command = "";

}
elsif($command eq "new_save" and $error_sw == 1){$command = "new"}
elsif($command eq "edit_save" and $error_sw == 1){$command = "edit_forcus"}

}



if($command eq "new"){

if($error_sw == 1){
$form_body = <<END;
@errors
<span style="color:#FF0066">$word{select_pic_again}</span>
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}



if($ip_rank eq "writer"){
$admit_form = qq|<input type="hidden" name="admit" id="admit" value="0" />|;
}
else{
$admit_form = <<END;
<input type="radio" name="admit" id="admit" value="1" checked>
$word{post}<br>
<input type="radio" name="admit" id="admit" value="0">
$word{pa}<br>
END
}

if($ip_rank eq "writer"){$writer = $ip_user_id}
else{$writer = ""}

$order = "edit_shop_article";
$command = "new_save";
&article_shop_form;

}



if($command eq "" or $command eq "edit"){

$page = $in{'page'};
$tar_tag = $in{'tar_tag'};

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

if($tar_tag ne ""){
foreach $tags (@tags){
if($tags eq $tar_tag){push(@article_adj, $_)}
}
}
else{push(@article_adj, $_)}
}
close(DAT);

foreach(@article_adj){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);

if($ip_rank eq "writer"){
if($ip_user_id == $writer){
if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;
}
}
else{
if($line_cnt >= $line_start){unshift(@article_line,$_)}
$line_cnt++;
}

if($line_cnt > $line_end){$next_page = 1; last}
}

%tags = ();
foreach(@tag_list){
$tags{$_} = $_;
}
foreach(keys(%tags)){
if($_ eq $tar_tag){$select = 'selected'}
else{$select = ''}
$option_line = qq|<option value="$_" $select>$_</option>|;
push(@tag_select, $option_line);
}


if($next_page == 1){$pager_next = qq|<a href="os.cgi?order=edit_shop_article&page=$page_next">Next >></a>|}
else{$pager_next = '<span style="color:#000">next >></span>'}
if($page > 1){$pager_prev = qq|<a href="os.cgi?order=edit_shop_article&page=$page_prev"><< Prev</a>|}
else{$pager_prev = '<span style="color:#000"><< prev</span>'}

%article_view;
foreach(@article_log){
chomp;
($log_id,$log_cnt) = split(/==/, $_);
$article_view{$log_id} = $log_cnt;
}

foreach(@article_line){
chomp;
my($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;

if($admit == 1){$ad_p = ""}
if($admit == 0){$ad_p = qq|<span style="color:#FF0066">PA</span>|}

($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($id);
$year = $year - 100;
$mon= ('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec') [$mon];

$article_line = <<END;
<tr>
<td width="200">$title</td>
<td><span style="font-size:12px; color:#999">$mon $mday, $year</span></td>
<td><span style="font-size:12px; color:#999">$article_view{$id}view</span></td>
<td><span style="font-size:12px; color:#999">$ad_p</span></td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="hidden" name="command" id="command" value="edit_forcus" />
<input type="submit" name="button" id="button" value="$word{edit}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="hidden" name="command" id="command" value="up" />
<input type="hidden" name="page" id="page" value="$page" />
<input type="submit" name="button" id="button" value="$word{up}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="hidden" name="command" id="command" value="down" />
<input type="hidden" name="page" id="page" value="$page" />
<input type="submit" name="button" id="button" value="$word{down}" />
</form>
</td>
<td width="10">
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$id" />
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="hidden" name="command" id="command" value="delete" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
</tr>
END

push(@article_lines, $article_line);
}

unless(@article_lines == 0){
unshift(@article_lines, '<table width="98%" border="0" cellpadding="3" cellspacing="3">');
push(@article_lines, '</table>');
}
else{
push(@article_lines, $word{article0});
}


$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<div align="center">
$word{select_tags} : <select name="tar_tag">
<option value="" >- ALL -</option>
@tag_select
</select>
<input type="hidden" name="order" id="order" value="edit_shop_article" />
<input type="submit" name="button" id="button" value="$word{select}" />
</div>
</form>
<br>
@article_lines
<br>
<div style="text-align: center"><pre>$pager_prev     Page : $page     $pager_next</pre></div>
END
$twlauncher5::fds_title = $word{menu_edit_product};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



if($command eq "edit_forcus"){

$tar_id = $in{'tar_id'};

if($error_sw == 1){
$form_body = <<END;
@errors
<span style="color:#FF0066">$word{select_pic_again}</span>
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}


elsif($error_sw == 0){
$article_location = "./dat/shop_article.cgi";
open(DAT, $article_location);
while(<DAT>){
chomp;
($id,$tags,$pic,$title,$intro,$body,$price,$stock,$admit) = split(/==/, $_);
if($tar_id == $id){
$title =~ s/<equal>/=/g;
$intro =~ s/<equal>/=/g;
$body =~ s/<equal>/=/g;
$writer =~ s/<equal>/=/g;
$intro =~ s/<br>/\n/g;
$body =~ s/<br>/\n/g;

if($pic ne ""){$ph_ex = 1}else{$ph_ex = 0}

if($stock == 0){$stock_ch0 = "selected"}
elsif($stock == 1){$stock_ch1 = "selected"}
elsif($stock == 2){$stock_ch2 = "selected"}

last;
}
}
close(DAT);

}


if($pic ne ""){$pcheck0 = qq|<a href="./img/$pic" target="blank">[$word{see_pic}]</a><br><input type="checkbox" name="del_ph" value="del"> : $word{delete_pic}<br>|;}
else{$pcheck0 = "";}


if($ip_rank eq "writer"){
$admit_form = qq|<input type="hidden" name="admit" id="admit" value="$admit" />|;
}
else{
if($admit == 1){$admit_ch1 = "checked"}
if($admit == 0){$admit_ch0 = "checked"}
$admit_form = <<END;
<input type="radio" name="admit" id="admit" value="1" $admit_ch1>
$word{post}<br>
<input type="radio" name="admit" id="admit" value="0" $admit_ch0>
$word{pa}<br>
END
}

$order = "edit_shop_article";
$command = "edit_save";
&article_shop_form;

}


$location = $word{menu_article};

}



sub article_shop_form{

$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{category}<br>
<input name="tags" id="tags" type="text" value="$tags" />
<br>
<br>
$word{inventory}<br>
<select name="stock">
<option value="0" $stock_ch0>$word{in_stock}</option>
<option value="1" $stock_ch1>$word{limited}</option>
<option value="2" $stock_ch2>$word{out_of_stock}</option>
</select>
<br>
<br>
$word{product_name}<br>
<input name="title" id="title" type="text" value="$title" />
<br>
<br>
$word{price}<br>
$word{money} <input name="price" id="price" type="text" style="width:50px;" value="$price" />
<br>
<br>
$word{main_pic}<br>
<input name="ph" id="ph" type="file" /><br>
$pcheck0
<br>
<br>
<br>
$word{introduction}<br>
<textarea name="intro" id="intro" class="editme">$intro</textarea>
<br>
<br>
$word{body}<br>
<textarea name="body" id="body" class="editme">$body</textarea>
<br>
<br><br>
$admit_form
<input type="hidden" name="order" id="order" value="$order" />
<input type="hidden" name="command" id="command" value="$command" />
<input type="hidden" name="tar_id" id="tar_id" value="$tar_id" />
<input type="hidden" name="pic" id="pic" value="$pic" />
<input type="hidden" name="writer" id="writer" value="$writer" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{product};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



sub edit_handf{

unless($ip_rank eq "master"){&user_error;}

if($command eq "new_save"){

$head_source = $in{'head_source'};
$foot_source = $in{'foot_source'};

$head_source =~ s/=/<equal>/g;
$foot_source =~ s/=/<equal>/g;

$head_source =~ s/\r\n/<return>/g;
$head_source =~ s/\r/<return>/g;
$head_source =~ s/\n/<return>/g;
$foot_source =~ s/\r\n/<return>/g;
$foot_source =~ s/\r/<return>/g;
$foot_source =~ s/\n/<return>/g;

$shead_source = $in{'shead_source'};
$sfoot_source = $in{'sfoot_source'};

$shead_source =~ s/=/<equal>/g;
$sfoot_source =~ s/=/<equal>/g;

$shead_source =~ s/\r\n/<return>/g;
$shead_source =~ s/\r/<return>/g;
$shead_source =~ s/\n/<return>/g;
$sfoot_source =~ s/\r\n/<return>/g;
$sfoot_source =~ s/\r/<return>/g;
$sfoot_source =~ s/\n/<return>/g;



$new_dat = <<END;
head_source==$head_source
foot_source==$foot_source
shead_source==$shead_source
sfoot_source==$sfoot_source
END


&lock;
if($save_error != 1){

$dat_location = "./dat/handf.cgi";
open(DAT, ">$dat_location");
print  DAT $new_dat;
close (DAT);
&unlock;
}


$form_body = <<END;
$mes$pc_error
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$dat_location = "./dat/handf.cgi";
open(DAT, $dat_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

$prm =~ s/<return>/\n/g;
if($sub eq "head_source"){$head_source = $prm}
elsif($sub eq "foot_source"){$foot_source = $prm}
elsif($sub eq "shead_source"){$shead_source = $prm}
elsif($sub eq "sfoot_source"){$sfoot_source = $prm}
}
close(DAT);



$form_body = <<END;
<ul id="tabNav">
<li class="tabParent"><a href="#tab01">$word{desktop}</a></li>
<li><a href="#tab02">$word{smart}</a></li>
</ul>

<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">

<br>
<ul id="tabArticle">

<li id="tab01">
$word{desktop_header_source}<br>
<textarea name="head_source" id="head_source" rows="5">$head_source</textarea>
<br>
<br>
$word{desktop_footer_source}<br>
<textarea name="foot_source" id="foot_source" rows="5">$foot_source</textarea>
<br>
</li>

<li id="tab02">
$word{smart_header_source}<br>
<textarea name="shead_source" id="shead_source" rows="5">$shead_source</textarea>
<br>
<br>
$word{smart_footer_source}<br>
<textarea name="sfoot_source" id="sfoot_source" rows="5">$sfoot_source</textarea>
<br>
</li>

</ul><br>
<input type="hidden" name="order" id="order" value="edit_handf" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
<script type="text/javascript" src="./lib/tab.js"></script>
END
$twlauncher5::fds_title = $word{menu_handf};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_handf};

}



sub edit_extra{

unless($ip_rank eq "master"){&error}

if($command eq "new_save"){

$left_top = $in{'left_top'};
$left_bottom = $in{'left_bottom'};
$center_top = $in{'center_top'};
$center_bottom = $in{'center_bottom'};
$right_top = $in{'right_top'};
$right_bottom = $in{'right_bottom'};

$left_top =~ s/=/<equal>/g;
$left_bottom =~ s/=/<equal>/g;
$center_top =~ s/=/<equal>/g;
$center_bottom =~ s/=/<equal>/g;
$right_top =~ s/=/<equal>/g;
$right_bottom =~ s/=/<equal>/g;
$left_top =~ s/\r\n/<return>/g;
$left_top =~ s/\r/<return>/g;
$left_top =~ s/\n/<return>/g;
$left_bottom =~ s/\r\n/<return>/g;
$left_bottom =~ s/\r/<return>/g;
$left_bottom =~ s/\n/<return>/g;
$center_top =~ s/\r\n/<return>/g;
$center_top =~ s/\r/<return>/g;
$center_top =~ s/\n/<return>/g;
$center_bottom =~ s/\r\n/<return>/g;
$center_bottom =~ s/\r/<return>/g;
$center_bottom =~ s/\n/<return>/g;
$right_top =~ s/\r\n/<return>/g;
$right_top =~ s/\r/<return>/g;
$right_top =~ s/\n/<return>/g;
$right_bottom =~ s/\r\n/<return>/g;
$right_bottom =~ s/\r/<return>/g;
$right_bottom =~ s/\n/<return>/g;

$smart_top = $in{'smart_top'};
$smart_bottom = $in{'smart_bottom'};
$smart_top =~ s/=/<equal>/g;
$smart_bottom =~ s/=/<equal>/g;
$smart_top =~ s/\r\n/<return>/g;
$smart_top =~ s/\r/<return>/g;
$smart_top =~ s/\n/<return>/g;
$smart_bottom =~ s/\r\n/<return>/g;
$smart_bottom =~ s/\r/<return>/g;
$smart_bottom =~ s/\n/<return>/g;


$new_extra_dat = <<END;
left_top==$left_top
left_bottom==$left_bottom
center_top==$center_top
center_bottom==$center_bottom
right_top==$right_top
right_bottom==$right_bottom
smart_top==$smart_top
smart_bottom==$smart_bottom
END

&lock;
if($save_error != 1){

$extra_location = "./dat/extra.cgi";
open(DAT, ">$extra_location");
print  DAT $new_extra_dat;
close (DAT);

&unlock;
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$extra_location = "./dat/extra.cgi";
open(DAT, $extra_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

$prm =~ s/<return>/\n/g;

if($sub eq "left_top"){$left_top = $prm}
elsif($sub eq "left_bottom"){$left_bottom = $prm}
elsif($sub eq "center_top"){$center_top = $prm}
elsif($sub eq "center_bottom"){$center_bottom = $prm}
elsif($sub eq "right_top"){$right_top = $prm}
elsif($sub eq "right_bottom"){$right_bottom = $prm}
elsif($sub eq "smart_top"){$smart_top = $prm}
elsif($sub eq "smart_bottom"){$smart_bottom = $prm}
}
close(DAT);


$form_body = <<END;
<ul id="tabNav">
<li class="tabParent"><a href="#tab01">$word{navi_col}</a></li>  
<li><a href="#tab02">$word{content_col}</a></li>  
<li><a href="#tab03">$word{extra_col}</a></li>  
<li><a href="#tab04">$word{smart}</a></li>  
</ul> 

<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">

<br>
<ul id="tabArticle">

<li id="tab01">
$word{navi_top_source}<br>
<textarea name="left_top" id="left_top" rows="5">$left_top</textarea>
<br>
<br>
$word{navi_bottom_source}<br>
<textarea name="left_bottom" id="left_bottom" rows="5">$left_bottom</textarea>
</li>

<li id="tab02">
$word{content_top_source}<br>
<textarea name="center_top" id="center_top" rows="5">$center_top</textarea>
<br>
<br>
$word{content_bottom_source}<br>
<textarea name="center_bottom" id="center_bottom" rows="5">$center_bottom</textarea>
</li>

<li id="tab03">
$word{extra_top_source}<br>
<textarea name="right_top" id="right_top" rows="5">$right_top</textarea>
<br>
<br>
$word{extra_bottom_source}<br>
<textarea name="right_bottom" id="right_bottom" rows="5">$right_bottom</textarea>
</li>

<li id="tab04">
$word{smart_top_source}<br>
<textarea name="smart_top" id="smart_top" rows="5">$smart_top</textarea>
<br>
<br>
$word{smart_bottom_source}<br>
<textarea name="smart_bottom" id="smart_bottom" rows="5">$smart_bottom</textarea>
</li>

</ul><br>
<input type="hidden" name="order" id="order" value="edit_extra" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
<script type="text/javascript" src="./lib/tab.js"></script>
END
$twlauncher5::fds_title = $word{menu_extra};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_extra};

}



sub edit_css{

unless($ip_rank eq "master"){&user_error;}

if($command eq "new_save"){

&lock;
if($save_error != 1){

$dat_location = "./css/pc.css";
open(DAT, ">$dat_location");
print  DAT $in{'pc_css'};
close (DAT);

$dat_location = "./css/smart.css";
open(DAT, ">$dat_location");
print  DAT $in{'smart_css'};
close (DAT);
&unlock;

}


$form_body = <<END;
$mes$pc_error
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$dat_location = "./css/pc.css";
open(DAT, $dat_location);
@pc_css = <DAT>;
close(DAT);

$dat_location = "./css/smart.css";
open(DAT, $dat_location);
@smart_css = <DAT>;
close(DAT);

$" = "";


$form_body = <<END;
<ul id="tabNav">
<li class="tabParent"><a href="#tab01">$word{desktop}</a></li>
<li><a href="#tab02">$word{smart}</a></li>
</ul>

<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">

<br>
<ul id="tabArticle">

<li id="tab01">
$word{edit_css_pc}<br>
<textarea name="pc_css" id="pc_css" style="height: 40em;">@pc_css</textarea>
<br>
</li>

<li id="tab02">
$word{edit_css_smart}<br>
<textarea name="smart_css" id="smart_css" style="height: 40em;">@smart_css</textarea>
<br>
</li>

</ul><br>
<br>
<input type="hidden" name="order" id="order" value="edit_css" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
<script type="text/javascript" src="./lib/tab.js"></script>
END
$twlauncher5::fds_title = $word{menu_css};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_css};

}



sub edit_layout{

unless($ip_rank eq "master"){&user_error;}

if($command eq "new_save"){

&lock;
if($save_error != 1){

$dat_location = "./css/layout.css";
open(DAT, ">$dat_location");
print  DAT $in{'layout_css'};
close (DAT);
&unlock;

}


$form_body = <<END;
$mes$pc_error
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$dat_location = "./css/layout.css";
open(DAT, $dat_location);
@layout_css = <DAT>;
close(DAT);
$" = "";


$form_body = <<END;
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{edit_css_pc}<br>
<textarea name="layout_css" id="layout_css" style="height: 40em;">@layout_css</textarea>
<br>
<br>
<input type="hidden" name="order" id="order" value="edit_layout" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{menu_layout_title};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_layout};

}



sub edit_user{

if($command eq "new"){

$new_id = time;
$newuser_rank = $in{'newuser_rank'};
$newuser_name = $in{'newuser_name'};
$newuser_pwd = $in{'newuser_pwd'};
$newuser_pwd2 = $in{'newuser_pwd2'};

$newuser_name =~ s/=/<equal>/g;
$newuser_pwd =~ s/=/<equal>/g;

$form_error = 0;
$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
($ch_etc1,$ch_etc2,$ch_name) = split(/==/, $_);
if($newuser_name eq $ch_name){$form_error = 1; push(@error_line, '<span style="color:#FF0066">user name is already exist. use other name.</span><br>')}
}
if($newuser_name eq ""){$form_error = 1; push(@error_line, '<span style="color:#FF0066">user name is not submitted</span><br>')}
if($newuser_pwd eq ""){$form_error = 1; push(@error_line, '<span style="color:#FF0066">password is not submitted</span><br>')}
if($newuser_pwd ne $newuser_pwd2){$form_error = 1; push(@error_line, '<span style="color:#FF0066">reconfirm password is not correct</span><br>')}


if($form_error == 0){

srand();
@ckey = ( "A".."Z", "a".."z", "0".."9", ".", "/" );
$ckey = $ckey[int(rand(64))] . $ckey[int(rand(64))];
$newuser_pwd = crypt($newuser_pwd, $ckey);

$new_user_line = "$new_id==$newuser_rank==$newuser_name==$newuser_pwd\n";

&lock;
if($save_error != 1){
$user_location = "./dat/user.cgi";
open(DAT, ">>$user_location");
print  DAT $new_user_line;
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$word{user_new}";
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}
else{
$form_body = <<END;
<span style="color:#FF0066">$word{user_new_error}</span><br>
@error_line
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}

}



if($command eq "edit"){

$tar_id = $in{'tar_id'};
$rank = $in{'rank'};
$newuser_name = $in{'newuser_name'};
$newuser_pwd = $in{'newuser_pwd'};
$newuser_pwd2 = $in{'newuser_pwd2'};

$newuser_name =~ s/=/<equal>/g;
$newuser_pwd =~ s/=/<equal>/g;

$form_error = 0;
$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
($ch_id,$ch_etc2,$ch_name) = split(/==/, $_);
if($tar_id ne $ch_id and $newuser_name eq $ch_name){$form_error = 1; push(@error_line, '<span style="color:#FF0066">user name is already exist. use other name.</span><br>')}
}
if($newuser_name eq ""){$form_error = 1; push(@error_line, '<span style="color:#FF0066">user name is not submitted</span><br>')}
if($newuser_pwd eq ""){$form_error = 1; push(@error_line, '<span style="color:#FF0066">password is not submitted</span><br>')}
if($newuser_pwd ne $newuser_pwd2){$form_error = 1; push(@error_line, '<span style="color:#FF0066">reconfirm password is not correct</span><br>')}


if($form_error == 0){

srand();
@ckey = ( "A".."Z", "a".."z", "0".."9", ".", "/" );
$ckey = $ckey[int(rand(64))] . $ckey[int(rand(64))];
$newuser_pwd = crypt($newuser_pwd, $ckey);

$new_user_line = "$tar_id==$rank==$newuser_name==$newuser_pwd\n";

$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
($id,$prm) = split(/==/, $_);

if($id == $tar_id){
push(@new_user_line, $new_user_line);
}

else{
push(@new_user_line, $_);
}

}

&lock;
if($save_error != 1){
$user_location = "./dat/user.cgi";
open(DAT, ">$user_location");
print  DAT @new_user_line;
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = qq|$mes<br><span style="color:#FF0066">$word{user_edit_alert}</span>|;
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}
else{
$form_body = <<END;
<span style="color:#FF0066">$word{user_edit_error}</span><br>
@error_line
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}

}



if($command eq "delete"){

$tar_id = $in{'tar_id'};

$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
($id,$etc,$tar_name) = split(/==/, $_);

if($id == $tar_id){

$tar_name =~ s/<equal>/=/g;

$form_body = <<END;
$word{delete_ask}<br>
$word{deleting_item} : $tar_name
<br>
<br>
<table border="0" cellpadding="0" cellspacing="10"><tr>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$tar_id" />
<input type="hidden" name="order" id="order" value="edit_user" />
<input type="hidden" name="command" id="command" value="deletion" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="order" type="hidden" id="order" value="edit_user" />
<input name="button" type="submit" id="button" value="$word{cancel}" />
</form>
</td>
</tr></table>
END
$twlauncher5::fds_title = $word{delete_item};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}

}

}



if($command eq "deletion"){

$tar_id = $in{'tar_id'};

$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
($id,$etc,$prm,$etc2) = split(/==/, $_);

if($id == $tar_id){
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;

$tar_name = $prm;
}
else{
push(@new_user_line, $_);
}

}

&lock;
if($save_error != 1){
$user_location = "./dat/user.cgi";
open(DAT, ">$user_location");
print  DAT @new_user_line;
close (DAT);
&unlock;
}


if($save_error != 1){
$mes = "$mes<br>$tar_name $word{deleted}";
}
else{
$mes = qq|$mes<br><div align="center"><a href="javascript:history.back()">back</a></div>|;
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$user_location = "./dat/user.cgi";
open(DAT, $user_location);

while(<DAT>){
chomp;
($user_id,$rank,$user,$pwd) = split(/==/, $_);
$user =~ s/<equal>/=/g;
$pwd =~ s/<equal>/=/g;

if($ip_rank eq "master"){
$del_menu = <<END;
<td>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_id" id="tar_id" type="hidden" value="$user_id" />
<input name="rank" id="rank" type="hidden" value="$rank" />
<input type="hidden" name="order" id="order" value="edit_user" />
<input type="hidden" name="command" id="command" value="delete" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
END
}

$user_line = <<END;
<tr>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<td>
<input name="newuser_name" id="newuser_name" type="text" style="width: 150;" size="24" value="$user" />
</td>
<td>
<input name="newuser_pwd" id="newuser_pwd" type="text" style="width: 120;" size="12" />
</td>
<td>
<input name="newuser_pwd2" id="newuser_pwd2" type="text" style="width: 120;" size="12" />
</td>
<td>
<input name="tar_id" id="tar_id" type="hidden" value="$user_id" />
<input name="rank" id="rank" type="hidden" value="$rank" />
<input type="hidden" name="order" id="order" value="edit_user" />
<input type="hidden" name="command" id="command" value="edit" />
<input type="submit" name="button" id="button" value="$word{save}" />
</td>
</form>
$del_menu
</tr>
END

if($ip_rank eq "writer" or $ip_rank eq "staff"){
if($user_id == $ip_user_id){
$self_line = <<END;
<table border="0" cellpadding="3" cellspacing="3"><tr>
<td>User ID</td>
<td>Password</td>
<td>Password (reconfirm)</td>
<td></td>
</tr>
$user_line
</table>
END
last;
}
}

elsif($ip_rank eq "master"){
if($rank eq "master"){push(@master_line, $user_line);}
elsif($rank eq "staff"){push(@staff_line, $user_line);}
elsif($rank eq "writer"){push(@writer_line, $user_line);}
}

}


$table_start = <<END;
<table border="0" cellpadding="3" cellspacing="3"><tr>
<td>$word{user_id}</td>
<td>$word{pwd}</td>
<td>$word{pwd_re}</td>
<td></td>
<td></td>
</tr>
END

$table_end = <<END;
</table>
END

if(@master_line == 0){@master_line = $word{user0}}
else{
unshift(@master_line, $table_start);
push(@master_line, $table_end);
}
if(@staff_line == 0){@staff_line = $word{user0}}
else{
unshift(@staff_line, $table_start);
push(@staff_line, $table_end);
}
if(@writer_line == 0){@writer_line = $word{user0}}
else{
unshift(@writer_line, $table_start);
push(@writer_line, $table_end);
}


if($command ne "delete"){

if($ip_rank eq "master"){

$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
User Level<br>
<select name="newuser_rank">
<option value="master" $master_ch>Master</option>
<option value="staff" $staff_ch>Staff</option>
<option value="writer" $writer_ch>Writer</option>
</select><br>
<br>
User ID<br>
<input name="newuser_name" id="newuser_name" type="text" size="24" value="" /><br>
<br>
Password<br>
<input name="newuser_pwd" id="newuser_pwd" type="text" size="12" value="" /><br>
<br>
Password (Reconfirm)<br>
<input name="newuser_pwd2" id="newuser_pwd2" type="text" size="12" value="" /><br>
<br>
<br>
<input type="hidden" name="order" id="order" value="edit_user" />
<input type="hidden" name="command" id="command" value="new" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{user_new_registration};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$form_body = <<END;
<br>
@master_line
</form>
<br>
END
$twlauncher5::fds_title = 'Master User';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$form_body = <<END;
<br>
@staff_line
</form>
<br>
END
$twlauncher5::fds_title = 'Staff User';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$form_body = <<END;
<br>
@writer_line
</form>
<br>
END
$twlauncher5::fds_title = 'Writer User';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}


elsif($ip_rank eq "writer" or $ip_rank eq "staff"){
$form_body = <<END;
<br>
$self_line
</form>
<br>
END
$twlauncher5::fds_title = $word{menu_user_setting};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}

}


$location = $word{menu_user_setting};

}



sub edit_meta{

unless($ip_rank eq "master"){&user_error;}

if($command eq "new_save"){

$meta_data = $in{'meta_data'};
$s_meta_data = $in{'s_meta_data'};

$meta_data =~ s/\r\n/<return>/g;
$meta_data =~ s/\r/<return>/g;
$meta_data =~ s/\n/<return>/g;
$s_meta_data =~ s/\r\n/<return>/g;
$s_meta_data =~ s/\r/<return>/g;
$s_meta_data =~ s/\n/<return>/g;

$meta_out_data = <<END;
meta_data==$meta_data
s_meta_data==$s_meta_data
END


&lock;
if($save_error != 1){

$meta_location = "./dat/meta.cgi";
open(DAT, ">$meta_location");
print  DAT $meta_out_data;
close (DAT);

&unlock;
}

$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}



$meta_location = "./dat/meta.cgi";
open(DAT, $meta_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$prm =~ s/\"/&quot;/g;
$prm =~ s/<return>/\n/g;

if($sub eq "meta_data"){$meta_data = $prm}
elsif($sub eq "s_meta_data"){$s_meta_data = $prm}
}


$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{desktop} $word{menu_header}<br>
<textarea name="meta_data" id="meta_data" rows="8">$meta_data</textarea>
<br>
$word{smart} $word{menu_header}<br>
<textarea name="s_meta_data" id="s_meta_data" rows="8">$s_meta_data</textarea>
<br>
<br>
<input type="hidden" name="order" id="order" value="edit_meta" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{menu_header};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_header};

}



sub edit_ini{

unless($ip_rank eq "master"){&user_error;}

if($command eq "new_save"){

$site_title =~ s/=/<equal>/g;

$error_sw = 0;
if($number_miniart eq ""){push(@errors, qq|<span style="color:#FF0066">$word{general_error_photo1_number1}</span><br>|); $error_sw = 1;}
unless($number_miniart =~ /^[0-9]{1,}$/){push(@errors, qq|<span style="color:#FF0066">$word{general_error_photo2_number2}</span><br>|); $error_sw = 1;}


if($error_sw == 0){

$new_ini_dat = <<END;
site_title==$site_title
number_miniart==$number_miniart
tag_sw==$tag_sw
tag_title==$tag_title
shop_sw==$shop_sw
shop_title==$shop_title
paypal_id==$paypal_id
news_sw==$news_sw
rank_sw==$rank_sw
END


&lock;
if($save_error != 1){
$ini_location = "./dat/ini.cgi";
open(DAT, ">$ini_location");
print  DAT $new_ini_dat;
close (DAT);
&unlock;
}


$form_body = <<END;
$mes
END
$twlauncher5::fds_title = $mes_title;
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();

}

elsif($error_sw == 1){
$form_body = <<END;
@errors
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();
}

}



if($tag_sw == 1){$tag_sw_ch = "checked"}
if($shop_sw == 1){$shop_sw_ch = "checked"}
if($news_sw == 1){$news_sw_ch = "checked"}
if($rank_sw == 1){$rank_sw_ch = "checked"}


$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
$word{site_title}<br>
<input name="site_title" id="site_title" type="text" value="$site_title" />
<br>
<br>
$word{num_article}<br>
<input name="number_miniart" id="number_miniart" type="text" value="$number_miniart" style="width:30px" /><br>
<br>
<br>
$word{tag_switch} : 
<input name="tag_sw" type="checkbox" id="tag_sw" value="1" $tag_sw_ch><br>
<br>
$word{tag_title} : <br>
<input name="tag_title" id="tag_title" type="text" value="$tag_title" /><br>
<br>
<br>
$word{shop_switch} : 
<input name="shop_sw" type="checkbox" id="shop_sw" value="1" $shop_sw_ch><br>
<br>
$word{shop_title} : <br>
<input name="shop_title" id="shop_title" type="text" value="$shop_title" /><br>
<br>
$word{paypal_account} : <br>
<input name="paypal_id" id="paypal_id" type="text" value="$paypal_id" /><br>
<br>
<br>
$word{newest_show} : <input name="news_sw" type="checkbox" id="news_sw" value="1" $news_sw_ch><br>
<br>
$word{popular_show} : <input name="rank_sw" type="checkbox" id="rank_sw" value="1" $rank_sw_ch><br>
<br>
<br>
<input type="hidden" name="order" id="order" value="edit_ini" />
<input type="hidden" name="command" id="command" value="new_save" />
<div align="center"><input type="submit" name="button" id="button" value="$word{save}" /></div>
</form>
<br>
END
$twlauncher5::fds_title = $word{menu_general};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_general};

}



sub access_log{

unless($ip_rank eq "master"){&user_error;}


$year_sl = $in{'year_sl'};
$month_sl = $in{'month_sl'};

if($year_sl eq ""){
$year_sl = $twlauncher5::year;
$month_sl = $twlauncher5::mon;
}

$year_now = $twlauncher5::year;

$cnt = 0;
while($cnt <= 2){
$op_year = $year_now - $cnt;
if($op_year == $year_sl){$std_year = 'selected'}
else{$std_year = ""}
$year_select = qq|<option value="$op_year" $std_year>$op_year</option>|;
push(@year_select, $year_select);
$cnt++;
}

@std = ();
$std[$month_sl] = 'selected';

$form_body = <<END;
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<select name="month_sl">
<option value="0" $std[0]>-</option>
<option value="1" $std[1]>1</option>
<option value="2" $std[2]>2</option>
<option value="3" $std[3]>3</option>
<option value="4" $std[4]>4</option>
<option value="5" $std[5]>5</option>
<option value="6" $std[6]>6</option>
<option value="7" $std[7]>7</option>
<option value="8" $std[8]>8</option>
<option value="9" $std[9]>9</option>
<option value="10" $std[10]>10</option>
<option value="11" $std[11]>11</option>
<option value="12" $std[12]>12</option>
</select>
<select name="year_sl">
@year_select
</select>
<input type="hidden" name="order" id="order" value="access_log" />
<input type="submit" name="button" id="button" value="View" />
</form>
END
$twlauncher5::fds_title = 'Date';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$log_cnt = 0;
$log_data = "./dat/access_log.cgi";
open(DAT, $log_data);
while(<DAT>){
chomp;
($log_time,$log_agent,$log_ip,$log_host,$log_langage) = split(/==/, $_);
($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($log_time);
$year = $year + 1900;
$mon = $mon + 1;

if($month_sl == 0){
if($year == $year_sl){
$logline = qq|<span style="font-size:12px">$mon $mday, $year $wday $hour:$min:$sec<br>$log_agent $log_ip $log_host $log_langage</span><br><br>|;
unshift(@logline, $logline);
$log_cnt++;
}
}
else{
if($year == $year_sl and $mon == $month_sl){
$logline = qq|<span style="font-size:12px">$mon $mday, $year $wday $hour:$min:$sec<br>$log_agent $log_ip $log_host $log_langage</span><br><br>|;
unshift(@logline, $logline);
$log_cnt++;
}
}

}

$form_body = <<END;
<br>
$log_cnt Access<br>
<br>
@logline
<br>
END
$twlauncher5::fds_title = 'Site Access Log';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location =$word{menu_access_log};

}



sub login_log{

unless($ip_rank eq "master"){&user_error;}


$year_sl = $in{'year_sl'};
$month_sl = $in{'month_sl'};

if($year_sl eq ""){
$year_sl = $twlauncher5::year;
$month_sl = $twlauncher5::mon;
}

$year_now = $twlauncher5::year;

$cnt = 0;
while($cnt <= 2){
$op_year = $year_now - $cnt;
if($op_year == $year_sl){$std_year = 'selected'}
else{$std_year = ""}
$year_select = qq|<option value="$op_year" $std_year>$op_year</option>|;
push(@year_select, $year_select);
$cnt++;
}

@std = ();
$std[$month_sl] = 'selected';

$form_body = <<END;
<br>
<form action="./os.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<select name="month_sl">
<option value="0" $std[0]>-</option>
<option value="1" $std[1]>1</option>
<option value="2" $std[2]>2</option>
<option value="3" $std[3]>3</option>
<option value="4" $std[4]>4</option>
<option value="5" $std[5]>5</option>
<option value="6" $std[6]>6</option>
<option value="7" $std[7]>7</option>
<option value="8" $std[8]>8</option>
<option value="9" $std[9]>9</option>
<option value="10" $std[10]>10</option>
<option value="11" $std[11]>11</option>
<option value="12" $std[12]>12</option>
</select>
<select name="year_sl">
@year_select
</select>
<input type="hidden" name="order" id="order" value="login_log" />
<input type="submit" name="button" id="button" value="View" />
</form>
<br>
END
$twlauncher5::fds_title = 'Date';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();



$log_cnt = 0;
$f_log_cnt = 0;
$log_data = "./dat/login_log.cgi";
open(DAT, $log_data);
while(<DAT>){
chomp;
($log_time,$log_agent,$log_ip,$log_host,$log_langage,$ip_user,$result) = split(/==/, $_);
($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) = localtime($log_time);
$year = $year + 1900;
$mon = $mon + 1;

if($month_sl == 0){
if($year == $year_sl){
$logline = qq|<span style="font-size:12px">$mon $mday, $year $wday $hour:$min:$sec<br>$log_agent $log_ip $log_host $log_langage name:$ip_user</span><br><br>|;
if($result eq "true"){
unshift(@logline, $logline);
$log_cnt++;
}
elsif($result eq "false"){
unshift(@f_logline, $logline);
$f_log_cnt++;
}
}
}
else{
if($year == $year_sl and $mon == $month_sl){
$logline = qq|<span style="font-size:12px">$mon $mday, $year $wday $hour:$min:$sec<br>$log_agent $log_ip $log_host $log_langage name:$ip_user</span><br><br>|;
if($result eq "true"){
unshift(@logline, $logline);
$log_cnt++;
}
elsif($result eq "false"){
unshift(@f_logline, $logline);
$f_log_cnt++;
}
}
}

}

$form_body = <<END;
<br>
$log_cnt Access<br>
<br>
@logline
<br>
END
$twlauncher5::fds_title = 'Correct Login';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$form_body = <<END;
<br>
$f_log_cnt Access<br>
<br>
@f_logline
<br>
END
$twlauncher5::fds_title = 'Incorrect Login';
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = $word{menu_os_log};

}



sub lock {

$save_error = 0;
$retry = 3;
while (!mkdir($lockdir, 0755)){
if (--$retry <= 0){
$mes_title = <<END;
ERROR
END
$mes = <<END;
System could not access to Data<br>
Server is busy. Try later.<br>
END
$save_error = 1;
last;
}
sleep(1)
}

}


sub unlock {

rmdir($lockdir);
$mes_title = $word{system_message};
$mes = $word{save_complete};

}



sub user_error{

$form_body = <<END;
<br><br>
<div align="center"><span style="color:#FF0066">User Error</span><br><br>
<a href="./operation.cgi">- Back to Login Page-</a></div><br>
END
$twlauncher5::fds_title = $word{error};
$twlauncher5::fds_body = $form_body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = "ERROR";

&output;

exit;

}



sub output{

$twlauncher5::site_title = "$site_title";
$twlauncher5::location = " : $location";

if($pr_mode eq "smart"){
$twlauncher5::css_order = "system_smart.css";
$twlauncher5::shead_source = '<a href="./os.cgi"><img src="./img/def/logo.png" style="height:40px; border:none; " /></a>';
}
else{
$twlauncher5::css_order = "system.css";
$twlauncher5::layout_order = "system_layout.css";
$twlauncher5::head_source = '<a href="./os.cgi"><img src="./img/def/logo.png" style="border:none; " /></a>';
}

$twlauncher5::foot_source = "";
$twlauncher5::p_foot_ph = "";

twlauncher5::head_launch();
twlauncher5::output();
twlauncher5::foot_launch();

}


__END__
