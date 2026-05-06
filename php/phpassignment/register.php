<?php
    $errors = [];
    if ($_POST){
        $username = trim($_POST['username']);
        $email = trim($_POST["email"]);
        $password1 = $_POST['password1'];
        $password2 = $_POST['password2'];

        include_once('Storage.php');
        $stor = new Storage(new JsonIO('json/users.json'));
        
        if ($username == '')
            $errors['username'] = 'Username cannot be empty';
        else if (str_contains($username, ' ')){
            $errors['username'] = 'Username cannot contain spaces';
        }else {
            $user = $stor -> findOne(['username' => $username]);
            if ($user !== null)
                $errors['username'] = 'Username is taken!';
        }

        if ($email == '')
            $errors['email'] = 'Email cannot be empty';
        else if (!filter_var($email, FILTER_VALIDATE_EMAIL)){
            $errors["email"] = "Must be a valid email!";
        }

        if ($password1 == '')
            $errors['password1'] = 'Password cannot be empty';
        else if(strlen($password1)<8){
            $errors['password1'] = 'Password must be at least 8 characters';
        }else if(!preg_match('/[A-Z]/', $password1)){
            $errors['password1'] = 'Password must contain uppercase';
        }else if(!preg_match('/[a-z]/', $password1)){
            $errors['password1'] = 'Password must contain lowercase';
        }else if(!preg_match('/\d/', $password1)){
            $errors['password1'] = 'Password must contain numeric characters';
        }

        if ($password1 != $password2)
            $errors['password2'] = 'Password must match!';

        if (count($errors) == 0){
            $stor -> add([
                "username" => $username,
                "email" => $email,
                "password" => password_hash($password1, PASSWORD_DEFAULT),
                "is_admin" => false
            ]);
            header('location: login.php');
            exit();
        }
    }
    // echo password_hash("admin", PASSWORD_DEFAULT)
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <form action="register.php" method="POST">
        Username: <input type="text" name="username" value="<?= $username ?? "" ?>"><?= $errors["username"] ?? "" ?><br>
        Email: <input type="text" name="email" value="<?= $email ?? "" ?>"><?= $errors["email"] ?? "" ?><br>
        Password: <input type="password" name="password1" value="<?= $password1 ?? "" ?>"><?= $errors["password1"] ?? "" ?><br>
        Confirm password: <input type="password" name="password2" value="<?= $password2 ?? "" ?>"><?= $errors["password2"] ?? "" ?><br>
        <button type="submit">Register</button>
    </form>
</body>
</html>