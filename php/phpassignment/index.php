<?php
    session_start();
    include_once('Storage.php');
    $stor = new Storage(new JsonIo('json/projects.json'));
    $projects = $stor -> findAll();
    $categStr =  new Storage(new JsonIo('json/categories.json'));
    $categs = $categStr -> findAll();
    $category = $_GET['category'] ?? 'all';

    $categ_proj =[];
    foreach($projects as $p){
        if ($p['status']==3||$p['status']==2){
            $id = $p['category'];
            $categ_proj[$id][] = $p;
        }
    }
    
    $users = new Storage(new JsonIo('json/users.json'));
    $user = null;
    if (isset($_SESSION['user_id']))
        $user = $users ->findById($_SESSION['user_id']);

    $votesStr = new Storage(new JsonIo('json/votes.json'));
    $votes = $votesStr -> findAll();

    $votedPerCategory= [];
    $userVoted =[];
    if (isset($user)){
        foreach($votesStr->findAll(['user'=>$user['id']]) as $vote){
            $userVoted[] = $vote['project'];

            $pr = $stor->findById($vote['project']);
            if ($pr){
                $categ = $pr['category'];
                if (!isset($votedPerCategory[$categ])) {
                    $votedPerCategory[$categ] = 0;
                }
                $votedPerCategory[$categ]++;
            }
        }
    }
    $votesNumbers = [];
    foreach ($votes as $vote){
        $prId = $vote['project'];
        if (!isset($votesNumbers[$prId])){
            $votesNumbers[$prId] = 0;
        }
        $votesNumbers[$prId]++;
    }
    $maxVotes = 3;
    // if (isset($user)){

    // }
    // <?php foreach( ($projects = $stor -> findMany(function($proj){$proj['category']===$c['id'];})) as $p):
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Main page</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <a href="<?= $user ? 'logout' : 'login'?>.php"><?= $user ? 'Logout' : 'Login'?></a><br>
    <?php if(isset($user)):?>
        <a href="projects-<?= $user['is_admin']==true ? 'admin' : 'own'?>.php">My projects</a><br>
        <a href="project-create.php">Create project</a><br>
    <?php endif; ?>

    <form method="get">
        <p>Show: <select name="category">
                <option value="all" <?= $category == 'all' ? "selected" : "" ?>>All</option>
                <?php foreach($categs as $c):?>
                    <option value="<?= $c['id']?>" <?= $category == $c['id'] ? "selected" : "" ?>><?= $c['text']?></option>

                <?php endforeach; ?>
        </select>
        <button type="submit">Filter</button>
    </form>
    </p>
    <h2>List of published projects:</h2>

    <?php foreach( $categs as $c):?>
        <?php if ($c['id']==$category||$category =='all'):?>
            <h3><?= $c["text"] ?></h3> <p>Votes left: <?= $maxVotes-($votedPerCategory[$c['id']]??0)?>
            
            <ul>
                <?php if (!empty($categ_proj[$c['id']])):?>
                    <?php foreach($categ_proj[$c['id']] as $p):?>
                            <li>
                                <a href="project.php?id=<?= $p['id'] ?>"><?= $p['title'] ?></a>
                                (<?= $votesNumbers[$p['id']] ?? 0 ?>)
                                <?php if (isset($user)):?>
                                    <form method="post" action="vote.php">
                                        <input type='hidden' name="project_id" value="<?= $p['id']?>">
                                        <button type="submit" <?= (in_array($p['id'],$userVoted)) || ($votedPerCategory[$p['category']]??0) >= $maxVotes ? 'disabled' : ''?>><?= in_array($p['id'],$userVoted) ? 'Voted' : 'Vote'?></button>
                                    </form>
                                    <?php if (in_array($p['id'],$userVoted)):?>
                                        <form method="post" action="unvote.php">
                                            <input type='hidden' name="project_id" value="<?= $p['id']?>">
                                            <button type="submit" ?>Unvote</button>
                                        </form>
                                        <?php endif; ?>
                                    <?php endif; ?>
                            </li>
                    <?php endforeach; ?>
                <?php else:?>
                    <li>No projects in category</li>
                <?php endif; ?>
            </ul>
            
        <?php endif; ?>
    <?php endforeach; ?>
    
</body>
</html>