<?php
    session_start();
    if (!isset($_SESSION['user_id'])){
        header('location: index.php');
        exit();
    }
    include_once('Storage.php');
    $stor = new Storage(new JsonIO('json/users.json'));
    $user = $stor -> findById($_SESSION['user_id']);

    $prStr = new Storage(new JsonIO('json/projects.json'));
    $projects = $prStr -> findAll(['owner' => $user['id']]);

    $statusStr = new Storage(new JsonIO('json/statuses.json'));
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Projects-own</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <a href="index.php">Back to main page</a><br>
    Created projects:
    <table>
        <tr>
            <td>Title</td>
            <td>Status</td>
        </tr>
        <?php foreach($projects as $p):?>
                <tr>
                    <td><a href="project.php?id=<?= $p['id'] ?>"><?= $p['title'] ?></a></td>
                    <td><?= $statusStr-> findById($p['status'])['text'] ?></td>
                </tr>
        <?php endforeach; ?>
     </table>
</body>
</html>