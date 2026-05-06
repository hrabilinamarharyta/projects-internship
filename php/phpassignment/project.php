<?php
    session_start();
    include_once('Storage.php');
    $stor = new Storage(new JsonIo('json/projects.json'));
    $id = $_GET['id'];
    $project = $stor -> findById($id);
    $usersSt = new Storage(new JsonIO('json/users.json'));
    $user = $usersSt -> findById($project['owner']);
    $categ = new Storage(new JsonIO('json/categories.json'));
    $categs = $categ -> findAll();
    $adm = false;
    $own = false;
    if (isset($_SESSION['user_id'])){
        $currUser= $usersSt-> findById($_SESSION['user_id']);
        $adm = $currUser['is_admin'];
        $own = $currUser['id'] == $project['owner'];
    }
    if ($project['status']!=2 && $project['status']!=3 && !$adm && !$own){
        header('location: index.php');
        exit();
    }
// {
//         "id": 126,
//         "status": 3,
//         "title": "Project4",
//         "description": "Lorem ipsum...",
//         "category": 3,
//         "postal_code": 1039,
//         "owner": 456,
//         "submitted": "2025-11-01 11:00",
//         "approved": "2025-12-05 07:00"
//     } 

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
    <a href="index.php">Back to main page</a>
    <h2>Project details:</h2>
    <b>Title: </b> <?= $project['title']?> <br>
    <b>Description: </b> <?= $project['description']?> <br>
    <b>Category: </b> <?= $categs[$project['category']]['text']?> <br>
    <b>Postal code: </b> <?= $project['postal_code']?> <br>
    <b>Submiting user: </b> <?= $user['username']?> <br>
    <b>Submition date: </b> <?= $project['submitted']?> <br>
    <b>Publication date: </b> <?= $project['approved']?> <br>

    <?php if ($adm && $project['status']==0):?>
        <form method="post" action="publish.php">
            <input type='hidden' name="project_id" value="<?= $project['id']?>">
            <button type="submit" ?>Publish</button>
        </form>
        <form method="post" action="reject.php">
            <input type='hidden' name="project_id" value="<?= $project['id']?>">
            <button type="submit">Reject</button>
        </form>
    <?php endif;?>


</body>
</html>