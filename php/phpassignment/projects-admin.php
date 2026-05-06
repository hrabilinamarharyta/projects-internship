<?php
    session_start();
    if (!isset($_SESSION['user_id'])){
        header('location: index.php');
        exit();
    }
    include_once('Storage.php');
    $stor = new Storage(new JsonIO('json/users.json'));
    $user = $stor -> findById($_SESSION['user_id']);
    if (!$user['is_admin']){
        header('location: index.php');
        exit();
    }
    $prStr = new Storage(new JsonIO('json/projects.json'));
    $projects = $prStr -> findAll(['status' => 0]);

    $statusStr = new Storage(new JsonIO('json/statuses.json'));

    $categStr =  new Storage(new JsonIo('json/categories.json'));
    $categs = $categStr -> findAll();
    $categ_proj =[];
    foreach($projects as $p){
        $id = $p['category'];
        $categ_proj[$id][] = $p;
    }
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
    <h2>Projects to review:</h2>
    <?php foreach( $categs as $c):?>
        <?php if (!empty($categ_proj[$c['id']])):?>
            <h3><?= $c["text"] ?></h3>
            <table>
                <tr>
                    <th>Title</th>
                    <th>Status</th>
                </tr>
                
                    <?php foreach($categ_proj[$c['id']] as $p):?>
                            <tr>
                                <td><a href="project.php?id=<?= $p['id'] ?>"><?= $p['title'] ?></a></td>
                                <td><?= $statusStr-> findById($p['status'])['text'] ?></td>
                            </tr>
                    <?php endforeach; ?>
                
            </table>
        <?php endif;?>
     <?php endforeach; ?>
</body>
</html>