/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package yogibear;

import java.awt.BorderLayout;
import java.awt.Dimension;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.sql.SQLException;
import java.util.ArrayList;
import javax.swing.JFrame;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JPanel;
import javax.swing.JTextArea;

/**
 *
 * @author krist
 */
public class YogiBearGUI{
    private JFrame frame;
    private GameEngine gameArea;
    private HighScores leaderboard;
    private JTextArea leaderboardArea;
    private JPanel leaderboardPanel;

    /**
     * Constructor initializes the game window and menu items.
     * @throws SQLException if there is an error connecting to the database for the leaderboard.
     */

    public YogiBearGUI() throws SQLException{
        frame = new JFrame("Yogi Bear");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.getContentPane().setLayout(new BorderLayout());
        leaderboard = new HighScores(10);
        leaderboardPanel = new JPanel();
       
        gameArea = new GameEngine(leaderboard);
        frame.getContentPane().add(gameArea, BorderLayout.CENTER);
        
        frame.setPreferredSize(new Dimension(1280, 720));
        JMenuBar menuBar = new JMenuBar();
        frame.setJMenuBar(menuBar);
        JMenu gameMenu = new JMenu("Choose");
        menuBar.add(gameMenu);
        JMenuItem restartMenuItem = new JMenuItem("RESTART");
        restartMenuItem.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                restart();
            }
        });
        gameMenu.add(restartMenuItem);
        JMenuItem leaderboardMenuItem = new JMenuItem("Leaderboard");
        leaderboardMenuItem.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent ae) {
                if(leaderboardPanel.isVisible()){
                    gameArea.inversePaused();
                    gameArea.startTImer();
                    gameArea.getGameLogic().resumeTimer();
                    leaderboardPanel.setVisible(false);
                }else{
                    gameArea.inversePaused();
                    gameArea.stopTImer();
                    gameArea.getGameLogic().pauseTimer();
                    showLeaderBoard();
                }
            }
        });
        gameMenu.add(leaderboardMenuItem);
        leaderboardPanel.setVisible(false);
        leaderboardArea = new JTextArea();
        leaderboardArea.setEditable(false);
        leaderboardPanel.add(leaderboardArea);
        frame.getContentPane().add(leaderboardPanel, BorderLayout.EAST);
        
        frame.setResizable(false);
        frame.pack();
        frame.setVisible(true);
    }
    /**
     * Restarts game ny resetting game area
     */
    private void restart(){
        gameArea.restart();
    }

    /**
     * Display leaderboard at right of screen Shows 10 highest scores
     */
    private void showLeaderBoard(){
        try{
            ArrayList<HighScore> list = leaderboard.getHighScores();
            String output = "LeaderBoard:\n";
            for (HighScore s : list){
                output+="\n"+s.getName()+" -- Score: "+s.getScore()+" -- Time: "+s.getTime();
            }
            leaderboardArea.setText(output);
            leaderboardPanel.setVisible(true);
            frame.repaint();
        }catch (SQLException ex) {
            
        }
        
    }
}
