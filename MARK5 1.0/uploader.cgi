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
}

&ReadParse;
$command = $in{'command'};
$sc = $in{'sc'};


&read_data;
&user_check;

&index;

&output;



sub read_data{

%word;

if(-e "./dat/lang_set.cgi"){$dat_location = "./dat/lang_set.cgi"}
elsif(-e "./dat/lang_set_en.cgi"){$dat_location = "./dat/lang_set_en.cgi"}
elsif(-e "./dat/lang_set_jp.cgi"){$dat_location = "./dat/lang_set_jp.cgi"}

open(DAT, $dat_location);
while(<DAT>){
chomp;
($sub,$prm) = split(/==/, $_);
$prm =~ s/<equal>/=/g;
$word{$sub} = $prm;
}
$twlauncher5::desktop = $word{desktop};
$twlauncher5::smart = $word{smart};
$twlauncher5::mobile = $word{mobile};


$header_line = <<END;
<meta NAME="ROBOTS" CONTENT="NOINDEX,NOFOLLOW,NOARCHIVE">
END

$twlauncher5::meta = "$header_line";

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
elsif($ip_rank eq "writer"){&user_error; exit;}

}



sub index{

if($command eq "upload"){

$file = $in{'file'};
$file_name   = $incfn{"file"};

if($file ne ""){
open OUT,">./file/$file_name";
binmode OUT;
print OUT $file;
close OUT;

$push_prm = <<END;
<div class="content_block">
<div class="content_title">$word{message}</div>
<div class="content_body">
$file_name $word{file_uploaded}
</div>
</div>
END
push(@body, $push_prm);
}

}


if($command eq "delete"){

$tar_name = $in{'tar_name'};

$body = <<END;
<table border="0" cellpadding="0" cellspacing="0">
<tr><td>
$word{delete_ask}<br>
$word{deleting_item} : $tar_name
<br>
<br>
</td></tr>
<tr><td>
<form action="./uploader.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="button" type="submit" id="button" value="$word{cancel}" />
</form>
</td>
<td>
<form action="./uploader.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_name" id="tar_name" type="hidden" value="$tar_name" />
<input type="hidden" name="command" id="command" value="deletion" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
</tr></table>
END

$push_prm = <<END;
<div class="content_block">
<div class="content_title">$word{massage}</div>
<div class="content_body">
$body
</div>
</div>
END
push(@body, $push_prm);

&output;
exit;
}


if($command eq "deletion"){

$tar_name = $in{'tar_name'};

unlink ("./file/$tar_name");

$push_prm = <<END;
<div class="content_block">
<div class="content_title">$word{massage}</div>
<div class="content_body">
$tar_name $word{deleted}
</div>
</div>
END
push(@body, $push_prm);

}

$site_url = "http://$ENV{SERVER_NAME}$ENV{SCRIPT_NAME}";
$site_url =~ s#[^/]+$##;

$file_location = './file';
opendir(DIR, $file_location);
@file_list = readdir(DIR);
close(DIR);

foreach(@file_list){
if($_ ne "." and $_ ne ".."){
$file_name ="./file/$_";
$f_date = (stat($file_name))[9];
$f_size = (stat($file_name))[7];
$file_data_line = qq|$_==$f_date==$f_size|;
push(@file_datas, $file_data_line);
}
}


if($sc == "11"){@file_datas = reverse sort { (split(/==/,$a))[0] cmp (split(/==/,$b))[0] } @file_datas;}
elsif($sc == "12"){@file_datas =  sort { (split(/==/,$a))[0] cmp (split(/==/,$b))[0] } @file_datas;}
elsif($sc == "21"){@file_datas = reverse sort { (split(/==/,$a))[1] <=> (split(/==/,$b))[1] } @file_datas;}
elsif($sc == "22"){@file_datas =  sort { (split(/==/,$a))[1] <=> (split(/==/,$b))[1] } @file_datas;}
elsif($sc == "31"){@file_datas = reverse sort { (split(/==/,$a))[2] <=> (split(/==/,$b))[2] } @file_datas;}
elsif($sc == "32"){@file_datas =  sort { (split(/==/,$a))[2] <=> (split(/==/,$b))[2] } @file_datas;}
else{@file_datas = reverse sort { (split(/==/,$a))[1] <=> (split(/==/,$b))[1] } @file_datas;}

foreach(@file_datas){
chomp;
($filename,$filedate,$filesize) = split(/==/, $_);
$file_loacation = "file/$filename";
$file_name =".$file_loacation";
$file_url = "$site_url$file_loacation";

if($filename =~ /(\.aif|\.aiff)$/i){$icon = "jpg.png"; $img_sw = 0;}
elsif($filename =~ /\.avi$/i){$icon = "avi.png"; $img_sw = 0;}
elsif($filename =~ /\.bmp$/i){$icon = "bmp.png"; $img_sw = 1;}
elsif($filename =~ /\.doc$/i){$icon = "doc.png"; $img_sw = 0;}
elsif($filename =~ /\.gif$/i){$icon = "gif.png"; $img_sw = 1;}
elsif($filename =~ /(\.jpg|\.jpeg|\.jpe|\.jfif|\.jfi|\.jif)$/i){$icon = "jpg.png"; $img_sw = 1;}
elsif($filename =~ /(\.mov|\.qt)$/i){$icon = "mov.png"; $img_sw = 0;}
elsif($filename =~ /\.mp3$/i){$icon = "mp3.png"; $img_sw = 0;}
elsif($filename =~ /(\.mp4|\.m4a|\.m4p|\.m4b|\.m4r|\.m4)$/i){$icon = "mp4.png"; $img_sw = 0;}
elsif($filename =~ /\.pdf$/i){$icon = "pdf.png"; $img_sw = 0;}
elsif($filename =~ /\.png$/i){$icon = "png.png"; $img_sw = 1;}
elsif($filename =~ /\.wav$/i){$icon = "wav.png"; $img_sw = 0;}
elsif($filename =~ /\.wmv$/i){$icon = "wmv.png"; $img_sw = 0;}
else{$icon = "etc.png"; $p_link = 0; $img_sw = 0;}

($sec, $min, $hour, $day, $mon, $year) = localtime($filedate);
$year = $year +1900;
$mon++;
$aft = $hour < 12 ? "AM" : "PM";
$hour = $hour > 12 ? $hour - 12 : $hour;

$hour = sprintf("%02d", $hour);
$min = sprintf("%02d", $min);

if($img_sw == 1){$img_tag = qq|<tr><td>IMG Tag</td><td><input type="text" onclick="this.select();" style="width: 200" value='<a href="$file_url"><IMG SRC="$file_url" width="100%" border="0"></a>'></td></tr>|}
else{$img_tag = ""}

$link_box = <<END;
<table border="0" cellpadding="3" cellspacing="3">
<tr><td>File URL</td><td><input type="text" onclick="this.select();" style="width: 200" value="$file_url"></td></tr>
<tr><td>Link Tag</td><td><input type="text" onclick="this.select();" style="width: 200" value='<a href="$file_url">$filename</a>'></td></tr>
$img_tag
</table>
END

$file_list = <<END;
<div style="text-align: center; padding:10px 10px 0px 0px;">
<table width="95%" bgcolor="#999999" border="0" cellpadding="5" cellspacing="3">
<tr >
<td bgcolor="#333333" rowspan="2" width="64"><div align="center"><a href="$file_name"><img src="./img/def/icon/$icon"  width="64" height="64" border="0" /></a></div></td>
<td bgcolor="#333333"><div style="padding:5; text-align:center;"><a href="$file_name">$filename</a></div></td>
<td bgcolor="#333333" width="120"><div style="padding:5; text-align:center;">$mon / $day / $year <br /> $hour : $min $aft</div></td>
<td bgcolor="#333333" width="120"><div style="padding:5; text-align:center;">$filesize byte</div></td>
<td width="20" rowspan="2" bgcolor="#333333">
<form action="./uploader.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="tar_name" id="tar_name" type="hidden" value="$filename" />
<input type="hidden" name="command" id="command" value="delete" />
<input type="submit" name="button" id="button" value="$word{delete}" />
</form>
</td>
</tr>
<tr>
<td bgcolor="#333333" colspan="3">
$link_box
</td>
</tr>
</table>
</div>
END
push(@file_line, $file_list);

}


if(@file_line == 0){@file_line = $word{file0}}

$push_prm = <<END;
<div class="content_block">
<div class="content_title">$word{file_upload}</div>
<div class="content_body">
<div align="center">
<form action="./uploader.cgi" method="post" enctype="multipart/form-data" name="form" id="form">
<input name="file" id="file" type="file" /><br>
<font size="1">$word{file_size_alert}</font>
<input type="hidden" name="command" id="command" value="upload" />
<br><br>
<input type="submit" name="button" id="button" value="$word{upload}" />
</form>
</div>
</div>
</div>
END
push(@body, $push_prm);

$push_prm = <<END;
<div class="content_block">
<div class="content_title">Sort</div>
<div class="content_body">
<div align="center">
Name : 
<Input type="button" value="△" onClick="location.href='./uploader.cgi?sc=12'">
<Input type="button" value="▽" onClick="location.href='./uploader.cgi?sc=11'">
 | Date : 
<Input type="button" value="△" onClick="location.href='./uploader.cgi?sc=22'">
<Input type="button" value="▽" onClick="location.href='./uploader.cgi?sc=21'">
 | Size : 
<Input type="button" value="△" onClick="location.href='./uploader.cgi?sc=32'">
<Input type="button" value="▽" onClick="location.href='./uploader.cgi?sc=31'">
</div>
</div>
</div>

<div class="content_block">
<div class="content_title">$word{menu_uploader}</div>
<div class="content_body">
@file_line
</div>
</div>
END
push(@body, $push_prm);

$location = $word{menu_uploader};

}



sub user_error{

$body = <<END;
<br><br>
<div align="center"><font color="#FF0066">User Error</font><br><br>
<a href="./operation.cgi">- Back to Login Page-</a></div><br>
END
$twlauncher5::fds_title = 'ERROR';
$twlauncher5::fds_body = $body;
$twlauncher5::fds_col = 'content';
twlauncher5::push_window();


$location = "ERROR";

&output;

exit;

}



sub output{

$twlauncher5::site_title = "MARK 5";
$twlauncher5::location = " : File Uploader";
$twlauncher5::css_order = "system.css";
$twlauncher5::layout_order = "system_layout.css";

twlauncher5::head_launch();
print @body;
twlauncher5::foot_launch();

}


__END__
