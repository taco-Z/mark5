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



&ReadParse;
$command = $in{'command'};

&read_data;
$user_location = "./dat/user.cgi";
&agent_check;

if($command eq "first_user"){&first_user}

elsif(-e "$user_location"){
open(DAT, $user_location);
$user_data = <DAT>;
if($user_data eq ""){$command = "first";}
}
else{$command = "first";}

if($command eq ""){&login_form}
elsif($command eq "login"){&login_check}
elsif($command eq "logout"){&logout_task}
elsif($command eq "first"){&first}
&output;



sub read_data{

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
$twlauncher5::mobile = qq|[$word{mobile}]|;


$ini_location = "./dat/ini.cgi";
open(DAT, $ini_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;

if($sub eq "site_title"){$site_title = $prm}
elsif($sub eq "owner_name"){$owner_name = $prm}
elsif($sub eq "owner_info"){$owner_info = $prm}
elsif($sub eq "number_article"){$number_article = $prm}
elsif($sub eq "info_sw"){$info_sw = $prm}
elsif($sub eq "qr_sw"){$qr_sw = $prm}

}
close(DAT);

}



sub agent_check{

if($pr_mode eq ""){
$log_time = time;
$log_agent = $ENV{'HTTP_USER_AGENT'};
$log_ip = $ENV{'REMOTE_ADDR'};
$log_host = gethostbyaddr(pack("C4", split('\$.', $log_ip)), 2) || $log_ip;
$log_langage = $ENV{'HTTP_ACCEPT_LANGUAGE'};
$log_line = "$log_time==$log_agent==$log_ip==$log_host==$log_langage==$ip_user\n";

if($log_agent =~ /iPod|iPhone|Android|BlackBerry|webOS|Windows Phone OS/i){$print_mode = 'smart'}
else{$print_mode = 'pc'}

}
else{
$print_mode = $pr_mode;
}


if($print_mode eq "smart"){
$twlauncher5::print_mode = 'smart';
}

elsif($print_mode eq "pc"){
$twlauncher5::print_mode = 'pc';
}

}



sub login_form{

$body =<<END;
<div style="width:100%; text-align:center;">
<form name="account" method="POST" action="./operation.cgi">
-Login-<br>
<br>
User ID : <br>
<input name="user" type="text" style="width: 200px;" id="user" autocapitalize="off"><br>
<br>
Password : <br>
<input name="pwd" type="password" style="width: 200px;" id="pwd" autocapitalize="off"><br>
<br>
<input type="hidden" name="command" value="login">
<input type="submit" name="Submit" value="Login">
</form>
</div>
END
$twlauncher5::fds_title = "-Login-";
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = "content";
twlauncher5::push_window();

$location = "Login";

}



sub login_check{

$ip_user = $in{'user'};
$ip_pwd = $in{'pwd'};

$user_found = 0;
$user_location = "./dat/user.cgi";
open(DAT, $user_location);
while(<DAT>){
chomp;
($user_id,$rank,$user,$pwd) = split(/==/, $_);
$user =~ s/<equal>/=/g;
$pwd =~ s/<equal>/=/g;

$ip_pwd_cd = crypt($ip_pwd, substr($pwd, 0, 2));

if($user eq $ip_user and $pwd eq $ip_pwd_cd){
$user_found = 1;
last;
}

}

if($user_found == 1){

$log_time = time;
$log_agent = $ENV{'HTTP_USER_AGENT'};
$log_ip = $ENV{'REMOTE_ADDR'};
$log_host = gethostbyaddr(pack("C4", split('\.', $log_ip)), 2) || $log_ip;
$log_langage = $ENV{'HTTP_ACCEPT_LANGUAGE'};

$log_line = "$log_time==$log_agent==$log_ip==$log_host==$log_langage==$ip_user==true\n";

$log_data = "./dat/login_log.cgi";
open (DAT, ">>$log_data");
print  DAT $log_line;
close (DAT);

&login_task;
}

elsif($user_found == 0){

$log_time = time;
$log_agent = $ENV{'HTTP_USER_AGENT'};
$log_ip = $ENV{'REMOTE_ADDR'};
$log_host = gethostbyaddr(pack("C4", split('\.', $log_ip)), 2) || $log_ip;
$log_langage = $ENV{'HTTP_ACCEPT_LANGUAGE'};

$log_line = "$log_time==$log_agent==$log_ip==$log_host==$log_langage==$ip_user==false\n";

$log_data = "./dat/login_log.cgi";
open (DAT, ">>$log_data");
print  DAT $log_line;
close (DAT);

&login_error;
}

}



sub login_task{

$body =<<END;
<div style="text-align:center;">
<img src="./img/def/loading.gif" border="0" />
</div>
END
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = "content";
twlauncher5::push_na();

print "Set-Cookie: user=$ip_user; path=/;\n";
print "Set-Cookie: pwd=$ip_pwd; path=/;\n";

$location = "Login";

$meta_lines = <<END;
<meta http-equiv="Refresh" content="1;URL=./os.cgi">
END

}



sub logout_task{

$body =<<END;
<div style="text-align:center;">
<img src="./img/def/loading.gif" border="0" />
</div>
END
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = "content";
twlauncher5::push_na();

print "Set-Cookie: user=; path=/;\n";
print "Set-Cookie: pwd=; path=/;\n";

$location = "Logout";

$meta_lines = <<END;
<meta http-equiv="Refresh" content="1;URL=./operation.cgi">
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
END

}



sub first{

$htaccess_dat = <<END;
DirectoryIndex index.cgi
END
$tar_location = './.htaccess';
open(DAT, ">$tar_location");
print  DAT $htaccess_dat;
close (DAT);

$body =<<END;
<form action="./operation.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<span style="font-size:14px; color:#F09;">
<br>
$word{required_fields}<br>
$mes<br>
</span>
<br>
$word{your_site_title}<br>
<input name="site_title" id="site_title" type="text" style="width: 200;" size="24" value="$site_title" / autocapitalize="off">
<br>
<br>
$word{your_user_id}<br>
<input name="user" id="user" type="text" style="width: 200;" size="24" value="$newuser_name"  autocapitalize="off"/><br>
<br>
$word{your_pwd}<br>
<input name="pwd" id="pwd" type="text" style="width: 200;" size="24" value="$newuser_pwd"  autocapitalize="off"/>
<br>
$word{your_pwd_re}<br>
<input name="pwd2" id="pwd2" type="text" style="width: 200;" size="24" value="$newuser_pwd2"  autocapitalize="off"/><br>
<br><br>
<div align="center">
$word{complete_alert}<br>
<br>
<input type="checkbox" name="bookmark" id="bookmark">
$word{bookmark_check}<br>
<br>
<input type="hidden" name="command" id="command" value="first_user" />
<input type="submit" name="button" id="button" value="$word{submit}" />
</div>
</form>
END
$twlauncher5::fds_title = "MARK 5 Set Up Wizard";
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$meta_lines = <<END;
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Cache-Control" content="no-cache">
<meta http-equiv="Expires" content="Thu, 01 Dec 1994 16:00:00 GMT">
END


$location = "Welcom to MARK 5";
}



sub first_user{

$site_title = $in{'site_title'};

$newuser_name = $in{'user'};
$newuser_pwd = $in{'pwd'};
$newuser_pwd2 = $in{'pwd2'};

$bookmark = $in{'bookmark'};


if($site_title eq "" or $newuser_name eq "" or $newuser_pwd eq "" or $newuser_pwd2 eq "" or $bookmark eq ""){
$mes = qq|<span style="font-size:16px; color:#FF0099">Required fields not complete.</span>|;
$error = 1;
}
elsif($mail_add ne $mail_add2){
$mes = qq|<span style="font-size:16px; color:#FF0099">Mail Address (reconfirm) is wrong.</span>|;
$error = 1;
}
elsif($newuser_pwd ne $newuser_pwd2){
$mes = qq|<span style="font-size:16px; color:#FF0099">Password (reconfirm) is wrong.</span>|;
$error = 1;
}


if($error == 1){&first;}
else{

$new_ini_dat = <<END;
site_title==$site_title
number_article==3
number_miniart==15
number_miniart2==3
news_sw==1
news_pos==right
rank_sw==1
rank_pos==right
END
$ini_location = "./dat/ini.cgi";
open(DAT, ">$ini_location");
print  DAT $new_ini_dat;
close (DAT);

$newuser_name =~ s/=/<equal>/g;
$newuser_pwd =~ s/=/<equal>/g;

srand();
@ckey = ( "A".."Z", "a".."z", "0".."9", ".", "/" );
$ckey = $ckey[int(rand(64))] . $ckey[int(rand(64))];
$newuser_pwd_cd = crypt($newuser_pwd, $ckey);

$new_id = time;
$newuser_rank = "master";
$new_user_line = "$new_id==$newuser_rank==$newuser_name==$newuser_pwd_cd\n";
$user_location = "./dat/user.cgi";
open(DAT, ">$user_location");
print  DAT $new_user_line;
close (DAT);


$log_time = time;
$log_agent = $ENV{'HTTP_USER_AGENT'};
$log_ip = $ENV{'REMOTE_ADDR'};
$log_host = gethostbyaddr(pack("C4", split('\.', $log_ip)), 2) || $log_ip;
$log_langage = $ENV{'HTTP_ACCEPT_LANGUAGE'};

$log_line = "$log_time==$log_agent==$log_ip==$log_host==$log_langage==$ip_user==true\n";

$log_data = "./dat/login_log.cgi";
open (DAT, ">>$log_data");
print  DAT $log_line;
close (DAT);



$site_url = "http://$ENV{SERVER_NAME}$ENV{SCRIPT_NAME}";
$site_url =~ s#[^/]+$##;

$to = 'wizard@turbo-works.com'; 
$from = "$site_title"; 
$subject = "New site starting up";
$body = <<END;
site_url = $site_url
END


if($word{lang} eq "jp"){
$subject = Jcode->new( $subject, "sjis")->jis; 
$from = Jcode->new( $from, "sjis")->jis; 
$body = Jcode->new( $body, "sjis")->jis; 

$subject = mimeencode($subject);
$from = &mimeencode($from);
}

$send_mail = "/usr/sbin/sendmail";
open(MAIL,"| $send_mail -t");

print MAIL "To: $to\n";
print MAIL "From: $from <$mail_add>\n";
print MAIL "Subject: $subject\n";
print MAIL "MIME-Version: 1.0\n";
print MAIL "Content-type: text/plain; charset=iso-2022-jp\n";
print MAIL "Content-Transfer-Encoding: 7bit\n";
print MAIL "\n";
print MAIL "$body\n";
close(MAIL);


$to = $mail_add;
$from = "$site_title"; 
$subject = "Test mail from $site_title";
$body = <<END;
Test mail from $site_title.
END



$ip_user = $newuser_name;
$ip_pwd = $newuser_pwd;

&login_task;
}

}



sub login_error{

$body =<<END;
<div align="center">
check your user ID or password<br><br>
<br>
<a href="./operation.cgi">- Back -</a>
</div>
END
$twlauncher5::fds_title = "-Login Error-";
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = "content";
twlauncher5::push_window();

$location = "error";

$meta_lines = <<END;
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Cache-Control" content="no-cache">
<meta http-equiv="Expires" content="Thu, 01 Dec 1994 16:00:00 GMT">
END

}



sub output{

$meta_lines = <<END;
$meta_lines
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
<script type="text/javascript" src="./lib/footerFixed.js"></script>
<script type="text/javascript" src="./lib/tab.js"></script>
END

$twlauncher5::site_title = "MARK 5";
$twlauncher5::location = " : $location";
$twlauncher5::meta = $meta_lines;

if($print_mode eq "smart"){
$twlauncher5::css_order = "system_smart.css";
$twlauncher5::shead_source = '<a href="./os.cgi"><img src="./img/def/logo.png" style="height:40px; border:none; " /></a>';
}
else{
$twlauncher5::css_order = "system.css";
$twlauncher5::layout_order = "system_layout.css";
$twlauncher5::head_source = '<a href="./os.cgi"><img src="./img/def/logo.png" style="border:none; " /></a>';

}

twlauncher5::head_launch();
twlauncher5::output();
twlauncher5::foot_launch();

}


__END__
