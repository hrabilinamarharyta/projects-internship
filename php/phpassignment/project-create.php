<?php
    session_start();
    date_default_timezone_set("Europe/Budapest");
    $errors = [];
    include_once('Storage.php');
    // $users = new Storage(new JsonIO('users.json'));

    $categ = new Storage(new JsonIO('json/categories.json'));
    $categs = $categ -> findAll();
    if ($_POST){
        $title = trim($_POST['title']);
        $description = trim($_POST["description"]);
        $category = $_POST['category'];
        $postal_code = $_POST['postal_code'];

        $stor = new Storage(new JsonIO('json/projects.json'));
        // $categs = new Storage(new JsonIO('categories.json'));
        
        if ($title == '')
            $errors['title'] = 'Project title cannot be empty';
        else if(strlen($title)<10)
            $errors['title'] = 'Title length should be at least 10 characters';

        if ($description == '')
            $errors['description'] = 'Project description cannot be empty';
        else if(strlen($description)<150)
            $errors['description'] = 'Title length should be at least 150 characters';
        
        if (!isset($categs[$category]['text']))
            $errors['category'] = 'Category should be "Local small project, Local large project, Equal opportunity Budapest or Green Budapest"';
        
        if ($postal_code == '')
            $errors['postal_code'] = 'Project postal code cannot be empty';
        else if (strlen($postal_code)!=4){
            $errors['postal_code'] = 'Project postal code should be 4-digit number';
        }else if ($postal_code!='1007' && !preg_match('/^1(0[1-9]|1[0-9]|2[1-3])[1-9]$/', $postal_code)){
            $errors['postal_code'] = 'Incorrect postal code format';
        }

        if (count($errors) == 0){
            $stor -> add([
                "status" => 0,
                "title" => $title,
                "description" => $description,
                "category" => $category,
                "postal_code" => $postal_code,
                "owner" => $_SESSION['user_id'],
                "submitted" => date("Y-m-d H:i:s"),
                "approved" => '-'
            ]);
            header('location: index.php');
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
    <form action="project-create.php" method="POST">
        Title: <input type="text" name="title" value="<?= $title ?? "" ?>"><?= $errors["title"] ?? "" ?><br>
        Description: <textarea name="description"><?= $description ?? "" ?></textarea><?= $errors["description"] ?? "" ?><br>
        
        Category: <select name="category">
            <option value="0" <?= ($category ?? false) == $categs[0]['id'] ? "selected" : "" ?>><?= $categs[0]['text']?></option>
            <option value="1" <?= ($category ?? false) == $categs[1]['id'] ? "selected" : "" ?>><?= $categs[1]['text']?></option>
            <option value="2" <?= ($category ?? false) == $categs[2]['id'] ? "selected" : "" ?>><?= $categs[2]['text']?></option>
            <option value="3" <?= ($category ?? false) == $categs[3]['id'] ? "selected" : "" ?>><?= $categs[3]['text']?></option>
        </select>
        <?= $errors["category"] ?? "" ?>
        <br>
        Postal code: <input type="text" name="postal_code" value="<?= $postal_code ?? "" ?>"><?= $errors["postal_code"] ?? "" ?><br>
        <button type="submit">Register</button>
    </form>
</body>
</html>